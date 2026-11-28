# Real run of the official EDC Samples

Outputs of the Eclipse EDC Samples (`transfer-00` to `transfer-03`, EDC 0.18.1, Samples commit 71a16a7)
run locally with two connectors (provider and consumer). Tokens are shortened.

| File | Step | Management API call |
|---|---|---|
| `1-asset.json` | provider creates asset | `POST :19193/management/v3/assets` |
| `2-policy.json` | provider creates policy definition | `POST :19193/management/v3/policydefinitions` |
| `3-cd.json` | provider creates contract definition | `POST :19193/management/v3/contractdefinitions` |
| `4-catalog.json`, `4b-dataset.json` | consumer fetches catalog | `POST :29193/management/v3/catalog/request` |
| `negotiate-contract.json`, `5-neg.json` | consumer starts negotiation | `POST :29193/management/v3/contractnegotiations` |
| `6-negstate.json`, `6b-agreement.json` | negotiation FINALIZED, agreement | `GET :29193/management/v3/contractnegotiations/{id}` |
| `start-transfer-pull.json`, `7-tp.json` | consumer starts transfer | `POST :29193/management/v3/transferprocesses` |
| `8-tpstate.json` | transfer STARTED | `GET :29193/management/v3/transferprocesses/{id}` |
| `9-edr.json` | endpoint data reference (address + token) | `GET :29193/management/v3/edrs/{id}/dataaddress` |

The connectors talk to each other over the DSP endpoint `http://localhost:19194/protocol/2025-1`
(protocol id `dataspace-protocol-http:2025-1`).

## Additional runs

- `out2/`: the same pull flow against a local backend (the documented data source
  `jsonplaceholder.typicode.com` was not reachable from the test machine, so the documented final
  fetch returned 502). With the local backend the data plane returned HTTP 200 with the token,
  401 without a token and 403 with a wrong token. Also a provider-push transfer that reached COMPLETED.
- `out3/`: `policy/policy-01-policy-enforcement` from the current Samples HEAD (commit 09fba54,
  EDC 1.0.0-RC8, Management API v4). With the consumer's region set to `us` the negotiation ended
  TERMINATED ("Policy in scope contract.negotiation not fulfilled ... 'location' EQ 'eu'");
  with region `eu` it reached FINALIZED.

Notes: the `transfer/` samples were removed from the Samples repository in October 2026 and were run
here from commit 71a16a7 (EDC 0.18.1, Management API v3, which logs a deprecation notice in favour of v4).
