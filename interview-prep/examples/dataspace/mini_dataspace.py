"""Mini dataspace: an educational simulation of a Dataspace Protocol (DSP) exchange.

This is NOT Eclipse EDC. It is a small teaching model in Python:
  * message types, endpoint paths and state machines follow the DSP specification
  * identity is a simplified form of DCP: a self-issued ID token (JWT signed by the
    participant) that carries a membership credential signed by a trusted issuer
  * policies are ODRL-shaped and evaluated by a tiny policy engine
  * HTTP runs in-process through ASGI test clients (no sockets)
"""
import time
import uuid
from datetime import datetime, timezone

import jwt
from cryptography.hazmat.primitives.asymmetric import ec
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.testclient import TestClient

DSP_CONTEXT = ["https://w3id.org/dspace/2025/1/context.jsonld"]
TRACE = []           # every protocol message, in order
DID_REGISTRY = {}    # did -> public key (stands in for resolving a did:web DID document)


def new_key():
    return ec.generate_private_key(ec.SECP256R1())


def pid():
    return "urn:uuid:" + str(uuid.uuid4())


def log(sender, receiver, method, path, msg_type, status, state=""):
    TRACE.append((sender, receiver, method, path, msg_type, status, state))


# ---------------------------------------------------------------- identity (simplified DCP)
class Issuer:
    """Trust anchor that signs credentials, e.g. the dataspace governance authority."""

    def __init__(self, did):
        self.did, self.key = did, new_key()
        DID_REGISTRY[did] = self.key.public_key()

    def issue(self, subject_did, claims):
        return jwt.encode({"iss": self.did, "sub": subject_did, "vc": {
            "type": ["VerifiableCredential", "MembershipCredential"],
            "credentialSubject": {"id": subject_did, **claims}}}, self.key, algorithm="ES256")


class Identity:
    def __init__(self, did, credentials=()):
        self.did, self.key, self.credentials = did, new_key(), list(credentials)
        DID_REGISTRY[did] = self.key.public_key()

    def id_token(self, audience):
        """Self-issued ID token: iss == sub == own DID, bound to one audience, short-lived."""
        now = int(time.time())
        return jwt.encode({"iss": self.did, "sub": self.did, "aud": audience, "iat": now,
                           "exp": now + 300, "jti": str(uuid.uuid4()), "vp": self.credentials},
                          self.key, algorithm="ES256")


class Verifier:
    def __init__(self, own_did, trusted_issuers):
        self.own_did, self.trusted, self.seen_jti = own_did, set(trusted_issuers), set()

    def verify(self, authorization):
        """Returns (participant DID, verified claims). Mirrors the DCP validation steps."""
        if not authorization or not authorization.startswith("Bearer "):
            raise HTTPException(401, "missing ID token")
        token = authorization[7:]
        try:
            unverified = jwt.decode(token, options={"verify_signature": False})
            did = unverified["sub"]
            if unverified["iss"] != did:
                raise HTTPException(401, "iss and sub differ")
            if did not in DID_REGISTRY:
                raise HTTPException(401, "DID cannot be resolved")
            body = jwt.decode(token, DID_REGISTRY[did], algorithms=["ES256"], audience=self.own_did)
        except jwt.PyJWTError as e:
            raise HTTPException(401, f"invalid ID token: {e}")
        if body["jti"] in self.seen_jti:
            raise HTTPException(401, "replayed token")
        self.seen_jti.add(body["jti"])
        claims = {}
        for vc_jwt in body.get("vp", []):
            issuer = jwt.decode(vc_jwt, options={"verify_signature": False})["iss"]
            if issuer not in self.trusted:
                continue                      # credential from an issuer we do not trust
            vc = jwt.decode(vc_jwt, DID_REGISTRY[issuer], algorithms=["ES256"])
            if vc["sub"] == did:              # credential must be about the presenter
                claims.update(vc["vc"]["credentialSubject"])
        return did, claims


# ---------------------------------------------------------------- policy engine (ODRL-shaped)
POLICY_FUNCTIONS = {      # leftOperand -> how to obtain the value (like EDC policy functions)
    "Membership": lambda claims, ctx: claims.get("membership"),
    "Region": lambda claims, ctx: claims.get("region"),
    "dateTime": lambda claims, ctx: ctx["now"],
}
OPERATORS = {"eq": lambda a, b: a == b, "isAnyOf": lambda a, b: a in b, "lteq": lambda a, b: a <= b}


def evaluate(policy, claims, ctx=None):
    """True only if every constraint of every permission holds. Unknown operands deny."""
    ctx = ctx or {"now": datetime.now(timezone.utc).isoformat()}
    problems = []
    for rule in policy.get("permission", []):
        for c in rule.get("constraint", []):
            fn = POLICY_FUNCTIONS.get(c["leftOperand"])
            if fn is None:
                if c["leftOperand"] == "purpose":
                    continue    # a usage rule the provider cannot verify from credentials
                problems.append(f"no policy function for {c['leftOperand']}")
                continue
            value = fn(claims, ctx)
            if value is None or not OPERATORS[c["operator"]](value, c["rightOperand"]):
                problems.append(f"{c['leftOperand']} {c['operator']} {c['rightOperand']} (got {value})")
    return (not problems), problems


# ---------------------------------------------------------------- provider connector
class Provider:
    def __init__(self, identity, trusted_issuers, base_url):
        self.identity, self.base_url = identity, base_url
        self.verifier = Verifier(identity.did, trusted_issuers)
        self.assets, self.policies, self.contract_defs = {}, {}, {}      # "management API" state
        self.negotiations, self.agreements, self.transfers, self.tokens = {}, {}, {}, {}
        self.peers = {}                                                    # callbackAddress -> client
        self.app = self._control_plane()
        self.client = TestClient(self.app)

    # -- management API (what the data owner configures; never exposed to other companies)
    def create_asset(self, asset_id, properties, data_source):
        self.assets[asset_id] = {"properties": properties, "source": data_source}

    def create_policy(self, policy_id, policy):
        self.policies[policy_id] = policy

    def create_contract_definition(self, cd_id, access_policy_id, contract_policy_id, asset_ids):
        self.contract_defs[cd_id] = {"access": access_policy_id, "contract": contract_policy_id,
                                     "assets": asset_ids}

    def _offers_for(self, claims, check_contract_policy=True):
        """Offers the requester may get. Like EDC, the catalog only lists offers whose access
        policy AND contract policy are satisfied by the requester's verified claims."""
        for cd_id, cd in self.contract_defs.items():
            if not evaluate(self.policies[cd["access"]], claims)[0]:
                continue
            if check_contract_policy and not evaluate(self.policies[cd["contract"]], claims)[0]:
                continue
            for asset_id in cd["assets"]:
                yield asset_id, {"@id": f"offer:{cd_id}:{asset_id}", "@type": "Offer",
                                 **self.policies[cd["contract"]]}

    def _control_plane(self):
        app = FastAPI(title="Provider connector (DSP endpoints + data plane)")

        @app.post("/catalog/request")
        def catalog(request: Request, authorization: str | None = Header(default=None)):
            did, claims = self.verifier.verify(authorization)
            datasets = [{"@id": asset_id, "@type": "Dataset", **self.assets[asset_id]["properties"],
                         "hasPolicy": [offer],
                         "distribution": [{"@type": "Distribution", "format": "HttpData-PULL",
                                           "accessService": "urn:service:connector"}]}
                        for asset_id, offer in self._offers_for(claims)]
            log(did, self.identity.did, "POST", "/catalog/request", "CatalogRequestMessage", 200,
                f"{len(datasets)} dataset(s)")
            return {"@context": DSP_CONTEXT, "@type": "Catalog", "participantId": self.identity.did,
                    "service": [{"@id": "urn:service:connector", "@type": "DataService",
                                 "endpointURL": self.base_url}],
                    "dataset": datasets}

        @app.post("/negotiations/request", status_code=201)
        def contract_request(msg: dict, authorization: str | None = Header(default=None)):
            did, claims = self.verifier.verify(authorization)
            offer_id = msg["offer"]["@id"]
            # access policy decides whether a negotiation may start at all;
            # the contract policy is evaluated when the negotiation is processed
            offers = {o["@id"]: (a, o) for a, o in self._offers_for(claims, check_contract_policy=False)}
            if offer_id not in offers:           # unknown offer, or access policy not satisfied
                log(did, self.identity.did, "POST", "/negotiations/request", msg["@type"], 400)
                raise HTTPException(400, "unknown offer")
            n = {"providerPid": pid(), "consumerPid": msg["consumerPid"], "state": "REQUESTED",
                 "consumer": did, "claims": claims, "asset": offers[offer_id][0],
                 "offer": offers[offer_id][1], "callback": msg["callbackAddress"]}
            self.negotiations[n["providerPid"]] = n
            log(did, self.identity.did, "POST", "/negotiations/request", msg["@type"], 201, "REQUESTED")
            return self._negotiation_view(n)

        @app.get("/negotiations/{provider_pid:path}")
        def get_negotiation(provider_pid: str, authorization: str | None = Header(default=None)):
            self.verifier.verify(authorization)
            return self._negotiation_view(self.negotiations[provider_pid])

        @app.post("/negotiations/{provider_pid:path}/agreement/verification")
        def verification(provider_pid: str, msg: dict, authorization: str | None = Header(default=None)):
            did, _ = self.verifier.verify(authorization)
            n = self.negotiations[provider_pid]
            if n["state"] != "AGREED" or n["consumer"] != did:
                raise HTTPException(400, "state transition not allowed")
            n["state"] = "VERIFIED"
            log(did, self.identity.did, "POST", "/negotiations/:providerPid/agreement/verification",
                msg["@type"], 200, "VERIFIED")
            return {}

        @app.post("/transfers/request", status_code=201)
        def transfer_request(msg: dict, authorization: str | None = Header(default=None)):
            did, claims = self.verifier.verify(authorization)
            agreement = self.agreements.get(msg["agreementId"])
            if agreement is None or agreement["assignee"] != did:
                log(did, self.identity.did, "POST", "/transfers/request", msg["@type"], 400)
                raise HTTPException(400, "no valid agreement")
            t = {"providerPid": pid(), "consumerPid": msg["consumerPid"], "state": "REQUESTED",
                 "agreementId": msg["agreementId"], "consumer": did, "claims": claims,
                 "callback": msg["callbackAddress"], "format": msg["format"]}
            self.transfers[t["providerPid"]] = t
            log(did, self.identity.did, "POST", "/transfers/request", msg["@type"], 201, "REQUESTED")
            return self._transfer_view(t)

        @app.post("/transfers/{provider_pid:path}/completion")
        def completion(provider_pid: str, msg: dict, authorization: str | None = Header(default=None)):
            did, _ = self.verifier.verify(authorization)
            self.transfers[provider_pid]["state"] = "COMPLETED"
            log(did, self.identity.did, "POST", "/transfers/:providerPid/completion", msg["@type"], 200,
                "COMPLETED")
            return {}

        # -- data plane: the only place where the actual data flows
        @app.get("/public/{asset_id}")
        def data(asset_id: str, authorization: str | None = Header(default=None)):
            if not authorization:
                raise HTTPException(401, "token required")
            t = self.transfers.get(self.tokens.get(authorization.removeprefix("Bearer "), ""))
            if t is None:
                raise HTTPException(401, "unknown token")
            agreement = self.agreements[t["agreementId"]]
            if t["state"] != "STARTED" or agreement["target"] != asset_id:
                raise HTTPException(403, f"transfer is {t['state']}")
            ok, why = evaluate(agreement, t["claims"])      # policy re-checked on every access
            if not ok:
                raise HTTPException(403, f"agreement no longer satisfied: {why}")
            return self.assets[asset_id]["source"]()

        return app

    def _negotiation_view(self, n):
        return {"@context": DSP_CONTEXT, "@type": "ContractNegotiation",
                "providerPid": n["providerPid"], "consumerPid": n["consumerPid"], "state": n["state"]}

    def _transfer_view(self, t):
        return {"@context": DSP_CONTEXT, "@type": "TransferProcess",
                "providerPid": t["providerPid"], "consumerPid": t["consumerPid"], "state": t["state"]}

    def _send(self, callback, path, msg, receiver):
        r = self.peers[callback].post(path, json=msg,
                                      headers={"Authorization": "Bearer " + self.identity.id_token(receiver)})
        return r.status_code

    # -- asynchronous work of the control plane (state machines advance here, not in the handlers)
    def process(self):
        worked = False
        for n in self.negotiations.values():
            if n["state"] == "REQUESTED":
                ok, why = evaluate(n["offer"], n["claims"])
                if not ok:
                    n["state"] = "TERMINATED"
                    msg = {"@context": DSP_CONTEXT, "@type": "ContractNegotiationTerminationMessage",
                           "providerPid": n["providerPid"], "consumerPid": n["consumerPid"],
                           "reason": why}
                    path = f"/callback/negotiations/{n['consumerPid']}/termination"
                    status = self._send(n["callback"], path, msg, n["consumer"])
                    log(self.identity.did, n["consumer"], "POST",
                        "/:callback/negotiations/:consumerPid/termination", msg["@type"], status,
                        "TERMINATED")
                else:
                    agreement = {"@id": pid(), "@type": "Agreement", "target": n["asset"],
                                 "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                 "assigner": self.identity.did, "assignee": n["consumer"],
                                 "permission": n["offer"]["permission"]}
                    self.agreements[agreement["@id"]] = agreement
                    n["agreementId"] = agreement["@id"]
                    msg = {"@context": DSP_CONTEXT, "@type": "ContractAgreementMessage",
                           "providerPid": n["providerPid"], "consumerPid": n["consumerPid"],
                           "agreement": agreement}
                    status = self._send(n["callback"], f"/callback/negotiations/{n['consumerPid']}/agreement",
                                        msg, n["consumer"])
                    n["state"] = "AGREED"
                    log(self.identity.did, n["consumer"], "POST",
                        "/:callback/negotiations/:consumerPid/agreement", msg["@type"], status, "AGREED")
                worked = True
            elif n["state"] == "VERIFIED":
                msg = {"@context": DSP_CONTEXT, "@type": "ContractNegotiationEventMessage",
                       "providerPid": n["providerPid"], "consumerPid": n["consumerPid"],
                       "eventType": "FINALIZED"}
                status = self._send(n["callback"], f"/callback/negotiations/{n['consumerPid']}/events",
                                    msg, n["consumer"])
                n["state"] = "FINALIZED"
                log(self.identity.did, n["consumer"], "POST",
                    "/:callback/negotiations/:consumerPid/events", msg["@type"], status, "FINALIZED")
                worked = True
        for t in self.transfers.values():
            if t["state"] == "REQUESTED":
                token = uuid.uuid4().hex                 # issued by the data plane, bound to this transfer
                self.tokens[token] = t["providerPid"]
                asset_id = self.agreements[t["agreementId"]]["target"]
                msg = {"@context": DSP_CONTEXT, "@type": "TransferStartMessage",
                       "providerPid": t["providerPid"], "consumerPid": t["consumerPid"],
                       "dataAddress": {"@type": "DataAddress", "endpointType": "https://w3id.org/idsa/v4.1/HTTP",
                                       "endpoint": f"{self.base_url}/public/{asset_id}",
                                       "endpointProperties": [
                                           {"@type": "EndpointProperty", "name": "authorization", "value": token},
                                           {"@type": "EndpointProperty", "name": "authType", "value": "bearer"}]}}
                status = self._send(t["callback"], f"/callback/transfers/{t['consumerPid']}/start", msg,
                                    t["consumer"])
                t["state"] = "STARTED"
                log(self.identity.did, t["consumer"], "POST", "/:callback/transfers/:consumerPid/start",
                    msg["@type"], status, "STARTED")
                worked = True
        return worked

    def terminate_transfer(self, provider_pid):
        self.transfers[provider_pid]["state"] = "TERMINATED"


# ---------------------------------------------------------------- consumer connector
class Consumer:
    def __init__(self, identity, trusted_issuers, callback_address):
        self.identity, self.callback = identity, callback_address
        self.verifier = Verifier(identity.did, trusted_issuers)
        self.negotiations, self.agreements, self.transfers = {}, {}, {}
        self.app = self._callbacks()
        self.client = TestClient(self.app)

    def _callbacks(self):
        app = FastAPI(title="Consumer connector (DSP callback endpoints)")

        @app.post("/callback/negotiations/{consumer_pid:path}/agreement")
        def agreement(consumer_pid: str, msg: dict, authorization: str | None = Header(default=None)):
            self.verifier.verify(authorization)
            n = self.negotiations[consumer_pid]
            n.update(state="AGREED", providerPid=msg["providerPid"], agreement=msg["agreement"])
            return {}

        @app.post("/callback/negotiations/{consumer_pid:path}/events")
        def event(consumer_pid: str, msg: dict, authorization: str | None = Header(default=None)):
            self.verifier.verify(authorization)
            n = self.negotiations[consumer_pid]
            n["state"] = msg["eventType"]
            self.agreements[n["agreement"]["@id"]] = n["agreement"]
            return {}

        @app.post("/callback/negotiations/{consumer_pid:path}/termination")
        def termination(consumer_pid: str, msg: dict, authorization: str | None = Header(default=None)):
            self.verifier.verify(authorization)
            self.negotiations[consumer_pid].update(state="TERMINATED", reason=msg.get("reason"))
            return {}

        @app.post("/callback/transfers/{consumer_pid:path}/start")
        def start(consumer_pid: str, msg: dict, authorization: str | None = Header(default=None)):
            self.verifier.verify(authorization)
            self.transfers[consumer_pid].update(state="STARTED", providerPid=msg["providerPid"],
                                                dataAddress=msg["dataAddress"])
            return {}

        return app

    def _auth(self, provider):
        return {"Authorization": "Bearer " + self.identity.id_token(provider.identity.did)}

    def request_catalog(self, provider):
        r = provider.client.post("/catalog/request", headers=self._auth(provider),
                                 json={"@context": DSP_CONTEXT, "@type": "CatalogRequestMessage"})
        r.raise_for_status()
        return r.json()

    def request_contract(self, provider, dataset_id, offer):
        consumer_pid = pid()
        self.negotiations[consumer_pid] = {"state": "REQUESTED", "provider": provider}
        provider.peers[self.callback] = self.client
        msg = {"@context": DSP_CONTEXT, "@type": "ContractRequestMessage", "consumerPid": consumer_pid,
               "offer": {**offer, "target": dataset_id}, "callbackAddress": self.callback}
        r = provider.client.post("/negotiations/request", json=msg, headers=self._auth(provider))
        if r.status_code != 201:
            self.negotiations[consumer_pid].update(state="TERMINATED", reason=r.json())
        return consumer_pid

    def request_transfer(self, provider, agreement_id):
        consumer_pid = pid()
        self.transfers[consumer_pid] = {"state": "REQUESTED", "provider": provider}
        msg = {"@context": DSP_CONTEXT, "@type": "TransferRequestMessage", "consumerPid": consumer_pid,
               "agreementId": agreement_id, "format": "HttpData-PULL", "callbackAddress": self.callback}
        r = provider.client.post("/transfers/request", json=msg, headers=self._auth(provider))
        if r.status_code != 201:
            self.transfers[consumer_pid].update(state="TERMINATED", reason=r.json())
        return consumer_pid

    def process(self):
        """Consumer side of the negotiation state machine: verify the agreement we received."""
        worked = False
        for consumer_pid, n in self.negotiations.items():
            if n["state"] == "AGREED" and not n.get("verification_sent"):
                provider = n["provider"]
                msg = {"@context": DSP_CONTEXT, "@type": "ContractAgreementVerificationMessage",
                       "providerPid": n["providerPid"], "consumerPid": consumer_pid}
                provider.client.post(f"/negotiations/{n['providerPid']}/agreement/verification",
                                     json=msg, headers=self._auth(provider))
                n["verification_sent"] = True
                worked = True
        return worked

    def pull(self, consumer_pid):
        """Consumer data plane: fetch the data with the token from the TransferStartMessage."""
        t = self.transfers[consumer_pid]
        address = t["dataAddress"]
        token = next(p["value"] for p in address["endpointProperties"] if p["name"] == "authorization")
        path = address["endpoint"].removeprefix(t["provider"].base_url)
        return t["provider"].client.get(path, headers={"Authorization": f"Bearer {token}"})


def run_until_idle(*participants):
    while any([p.process() for p in participants]):
        pass
