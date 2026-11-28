"""Minimal Python client for the Eclipse EDC Management API.

Tested against the connectors of the EDC Samples (EDC 0.18.1, Management API v3 paths).
Current EDC uses /v4 paths with an X-Api-Key header; the flow is the same.

A program never speaks the Dataspace Protocol itself. It tells its own connector what to do
through the Management API, and the connectors exchange the DSP messages with each other.
"""
import time

import requests

EDC = {"@vocab": "https://w3id.org/edc/v0.0.1/ns/"}
ODRL = "http://www.w3.org/ns/odrl.jsonld"
PROTOCOL = "dataspace-protocol-http:2025-1"


class ManagementApi:
    def __init__(self, base_url):
        self.base = base_url.rstrip("/")
        self.http = requests.Session()
        self.http.trust_env = False            # local connectors: do not send requests through a proxy

    def post(self, path, body):
        r = self.http.post(self.base + path, json=body, timeout=30)
        r.raise_for_status()
        return r.json()

    def get(self, path):
        r = self.http.get(self.base + path, timeout=30)
        r.raise_for_status()
        return r.json()


class Provider(ManagementApi):
    """What a data owner configures on its own connector."""

    def create_asset(self, asset_id, properties, backend_url):
        return self.post("/v3/assets", {
            "@context": EDC, "@id": asset_id, "properties": properties,
            "dataAddress": {"type": "HttpData", "baseUrl": backend_url, "proxyPath": "true"}})

    def create_policy(self, policy_id, permissions):
        return self.post("/v3/policydefinitions", {
            "@context": EDC, "@type": "PolicyDefinition", "@id": policy_id,
            "policy": {"@context": ODRL, "@type": "Set",
                       "permission": permissions, "prohibition": [], "obligation": []}})

    def create_contract_definition(self, definition_id, access_policy_id, contract_policy_id, asset_id):
        return self.post("/v3/contractdefinitions", {
            "@context": EDC, "@id": definition_id,
            "accessPolicyId": access_policy_id, "contractPolicyId": contract_policy_id,
            "assetsSelector": [{"@type": "Criterion", "operandLeft": "https://w3id.org/edc/v0.0.1/ns/id",
                                "operator": "=", "operandRight": asset_id}]})


class Consumer(ManagementApi):
    """What a data user asks its own connector to do."""

    def __init__(self, base_url, provider_id, provider_dsp_url):
        super().__init__(base_url)
        self.provider_id, self.provider_dsp_url = provider_id, provider_dsp_url

    def _counterparty(self):
        return {"counterPartyId": self.provider_id, "counterPartyAddress": self.provider_dsp_url,
                "protocol": PROTOCOL}

    def catalog(self):
        """Returns the provider's datasets, each with its offers (hasPolicy) and distributions."""
        catalog = self.post("/v3/catalog/request", {"@context": EDC, **self._counterparty()})
        datasets = catalog.get("dataset", [])
        return datasets if isinstance(datasets, list) else [datasets]

    def negotiate(self, dataset, timeout=60):
        """Starts a contract negotiation for the dataset's first offer and waits for the outcome."""
        offer = dataset["hasPolicy"][0]
        policy = {"@context": ODRL, "@id": offer["@id"], "@type": "Offer",
                  "assigner": self.provider_id, "target": dataset["@id"]}
        for rule in ("permission", "prohibition", "obligation"):
            if offer.get(rule):
                policy[rule] = offer[rule]
        negotiation_id = self.post("/v3/contractnegotiations", {
            "@context": EDC, "@type": "ContractRequest", **self._counterparty(), "policy": policy})["@id"]
        states = []
        deadline = time.time() + timeout
        while time.time() < deadline:
            negotiation = self.get(f"/v3/contractnegotiations/{negotiation_id}")
            if not states or states[-1] != negotiation["state"]:
                states.append(negotiation["state"])
            if negotiation["state"] in ("FINALIZED", "TERMINATED"):
                return negotiation, states
            time.sleep(0.5)
        raise TimeoutError(f"negotiation {negotiation_id} still {states[-1]}")

    def agreement(self, agreement_id):
        return self.get(f"/v3/contractagreements/{agreement_id}")

    def transfer_pull(self, agreement_id, timeout=60):
        """Starts a consumer-pull transfer and returns the endpoint data reference (address + token)."""
        transfer_id = self.post("/v3/transferprocesses", {
            "@context": EDC, "@type": "TransferRequestDto", "connectorId": self.provider_id,
            "counterPartyAddress": self.provider_dsp_url, "contractId": agreement_id,
            "protocol": PROTOCOL, "transferType": "HttpData-PULL"})["@id"]
        states = []
        deadline = time.time() + timeout
        while time.time() < deadline:
            state = self.get(f"/v3/transferprocesses/{transfer_id}")["state"]
            if not states or states[-1] != state:
                states.append(state)
            if state == "STARTED":
                return transfer_id, self.get(f"/v3/edrs/{transfer_id}/dataaddress"), states
            if state == "TERMINATED":
                raise RuntimeError("transfer terminated")
            time.sleep(0.5)
        raise TimeoutError(f"transfer {transfer_id} still {states[-1]}")

    def fetch(self, edr, path=""):
        """The data itself comes from the provider's data plane, not from the Management API."""
        r = self.http.get(edr["endpoint"] + path, headers={"Authorization": edr["authorization"]}, timeout=30)
        return r.status_code, (r.json() if r.ok else r.text)
