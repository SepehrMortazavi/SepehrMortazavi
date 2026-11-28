"""End-to-end scenario on the mini dataspace: catalog -> negotiation -> transfer -> data.

Run:  python scenario.py
"""
import json

import jwt

from mini_dataspace import (TRACE, Consumer, Identity, Issuer, Provider, new_key, run_until_idle)

INVENTORY = {"BS-100": {"name": "Bremsscheibe vorne", "quantity": 42}}


def setup():
    authority = Issuer("did:web:authority.example")            # trust anchor of the dataspace
    trusted = [authority.did]

    def participant(did, claims=None):
        ident = Identity(did)
        if claims:
            ident.credentials.append(authority.issue(did, claims))
        return ident

    provider = Provider(participant("did:web:supplier-a.example", {"membership": "active", "region": "EU"}),
                        trusted, base_url="https://supplier-a.example/dsp")
    # --- what the provider configures through its management API ---
    provider.create_asset("inventory-api", {"title": "Brake disc stock levels"},
                          data_source=lambda: INVENTORY)
    provider.create_policy("members-only", {"permission": [{"action": "use", "constraint": [
        {"leftOperand": "Membership", "operator": "eq", "rightOperand": "active"}]}]})
    provider.create_policy("eu-production-planning", {"permission": [{"action": "use", "constraint": [
        {"leftOperand": "Region", "operator": "eq", "rightOperand": "EU"},
        {"leftOperand": "purpose", "operator": "eq", "rightOperand": "production-planning"}]}]})
    provider.create_contract_definition("cd-1", access_policy_id="members-only",
                                        contract_policy_id="eu-production-planning",
                                        asset_ids=["inventory-api"])

    consumers = {
        "B (member, EU)": Consumer(participant("did:web:carmaker-b.example", {"membership": "active", "region": "EU"}),
                                   trusted, "https://carmaker-b.example"),
        "C (no credential)": Consumer(participant("did:web:company-c.example"),
                                      trusted, "https://company-c.example"),
        "D (member, US)": Consumer(participant("did:web:company-d.example", {"membership": "active", "region": "US"}),
                                   trusted, "https://company-d.example"),
    }
    return provider, consumers


def short(did):
    return did.replace("did:web:", "").replace(".example", "")


def print_trace(start=0):
    for sender, receiver, method, path, msg_type, status, state in TRACE[start:]:
        print(f"  {short(sender):10} -> {short(receiver):10} {method} {path:52} {msg_type:38} {status} {state}")


if __name__ == "__main__":
    provider, consumers = setup()
    b = consumers["B (member, EU)"]

    print("=== 1. Catalog as seen by each company ===")
    for name, c in consumers.items():
        print(f"  {name:18} sees {len(c.request_catalog(provider)['dataset'])} dataset(s)")
    catalog = b.request_catalog(provider)
    dataset = catalog["dataset"][0]
    print(json.dumps(dataset, indent=2))

    print("\n=== 2. Company B: negotiation and transfer ===")
    mark = len(TRACE)
    n_id = b.request_contract(provider, dataset["@id"], dataset["hasPolicy"][0])
    run_until_idle(provider, b)
    negotiation = b.negotiations[n_id]
    agreement = negotiation["agreement"]
    t_id = b.request_transfer(provider, agreement["@id"])
    run_until_idle(provider, b)
    response = b.pull(t_id)
    print_trace(mark)
    print("  negotiation state:", negotiation["state"], "| transfer state:", b.transfers[t_id]["state"])
    print("  agreement:", json.dumps({k: agreement[k] for k in ("@type", "target", "assigner", "assignee")}))
    print("  data plane GET ->", response.status_code, response.json())

    print("\n=== 3. Company D (member, US) and company C (no credential) request the offer id directly ===")
    for name in ("D (member, US)", "C (no credential)"):
        c = consumers[name]
        mark = len(TRACE)
        n = c.request_contract(provider, dataset["@id"], dataset["hasPolicy"][0])
        run_until_idle(provider, c)
        print_trace(mark)
        print(f"  {name}: negotiation state:", c.negotiations[n]["state"], "| reason:", c.negotiations[n].get("reason"))

    print("\n=== 4. Attacks and failures ===")
    d = consumers["D (member, US)"]
    path = "/public/inventory-api"
    print("  data plane without token        ->", provider.client.get(path).status_code)
    print("  data plane with made-up token   ->",
          provider.client.get(path, headers={"Authorization": "Bearer abc"}).status_code)
    forged = jwt.encode({"iss": b.identity.did, "sub": b.identity.did, "aud": provider.identity.did,
                         "exp": 9999999999, "jti": "x"}, new_key(), algorithm="ES256")
    r = provider.client.post("/catalog/request", json={}, headers={"Authorization": f"Bearer {forged}"})
    print("  ID token signed with wrong key  ->", r.status_code, r.json()["detail"])
    token = b.identity.id_token(provider.identity.did)
    first = provider.client.post("/catalog/request", json={}, headers={"Authorization": f"Bearer {token}"})
    second = provider.client.post("/catalog/request", json={}, headers={"Authorization": f"Bearer {token}"})
    print("  same ID token used twice        ->", first.status_code, "then", second.status_code,
          second.json()["detail"])
    r = provider.client.post("/transfers/request", headers={
        "Authorization": "Bearer " + d.identity.id_token(provider.identity.did)}, json={
        "@type": "TransferRequestMessage", "consumerPid": "urn:uuid:x", "agreementId": agreement["@id"],
        "format": "HttpData-PULL", "callbackAddress": d.callback})
    print("  D reuses B's agreement id       ->", r.status_code, r.json()["detail"])
    provider.terminate_transfer(b.transfers[t_id]["providerPid"])
    r = b.pull(t_id)
    print("  B pulls after provider terminated ->", r.status_code, r.json()["detail"])
