"""Supplier side: publish two offers on the provider connector (run once).

The purpose is published as an asset property. A real deployment would express it as an ODRL
constraint, which needs a policy function for `purpose` in the provider connector (an EDC extension).
"""
import requests

from edc_client import Provider

provider = Provider("http://localhost:19193/management")
OFFERS = [("brake-disc-stock", "Brake disc stock levels", "production-planning", "http://localhost:8765/stock"),
          ("brake-disc-prices", "Brake disc price list", "price-benchmarking", "http://localhost:8765/prices")]

for call in ([lambda: provider.create_policy("open", [])] +
             [lambda a=a: provider.create_asset(a[0], {"name": a[1], "contenttype": "application/json",
                                                       "purpose": a[2]}, a[3]) for a in OFFERS] +
             [lambda a=a: provider.create_contract_definition("cd-" + a[0], "open", "open", a[0]) for a in OFFERS]):
    try:
        print("created", call()["@id"])
    except requests.HTTPError as e:
        if e.response.status_code != 409:          # 409 = already exists, fine when run again
            raise
        print("already exists")
