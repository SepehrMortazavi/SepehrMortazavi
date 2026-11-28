"""Full flow against two real EDC connectors: offer -> catalog -> negotiation -> transfer -> data.

Needs the provider and consumer connectors of the EDC Samples running locally, and a backend
that serves the stock data at http://localhost:8765/stock (see README.md).
"""
import json
import uuid

import requests

from edc_client import Consumer, Provider

provider = Provider("http://localhost:19193/management")
consumer = Consumer("http://localhost:29193/management", provider_id="provider",
                    provider_dsp_url="http://localhost:19194/protocol/2025-1")
run = uuid.uuid4().hex[:6]                       # fresh ids so the script can be repeated
asset_id = f"brake-disc-stock-{run}"

print("== provider: asset, policy, contract definition")
provider.create_asset(asset_id, {"name": "Brake disc stock levels", "contenttype": "application/json",
                                 "purpose": "production-planning"}, "http://localhost:8765/stock")
try:        # a usage constraint needs a policy function in the connector; this runtime has none for "purpose"
    provider.create_policy(f"planning-only-{run}", [{"action": "use", "constraint": {
        "@type": "AtomicConstraint", "leftOperand": "purpose", "operator": "eq",
        "rightOperand": "production-planning"}}])
except requests.HTTPError as e:
    print("policy with a 'purpose' constraint rejected:", e.response.status_code)
    for problem in e.response.json():
        print("   ", problem["message"][:118])
provider.create_policy(f"open-{run}", [])
provider.create_contract_definition(f"cd-{run}", f"open-{run}", f"open-{run}", asset_id)

print("== consumer: catalog")
dataset = next(d for d in consumer.catalog() if d["@id"] == asset_id)
print(json.dumps({"@id": dataset["@id"], "edc:purpose": dataset.get("edc:purpose"),
                  "hasPolicy": dataset["hasPolicy"],
                  "formats": [d["format"] for d in dataset["distribution"]]}, indent=1))

print("== consumer: negotiation")
negotiation, states = consumer.negotiate(dataset)
print("states seen:", " -> ".join(states))
agreement = consumer.agreement(negotiation["contractAgreementId"])
print("agreement:", agreement["@id"], "| policy:", json.dumps(agreement["policy"])[:330])

print("== consumer: transfer")
transfer_id, edr, states = consumer.transfer_pull(agreement["@id"])
print("states seen:", " -> ".join(states))
print("EDR endpoint:", edr["endpoint"], "| token:", edr["authorization"][:20] + "...")

print("== data plane")
print("with token   :", *consumer.fetch(edr))
status, _ = consumer.fetch({"endpoint": edr["endpoint"], "authorization": "wrong"})
print("wrong token  :", status)
