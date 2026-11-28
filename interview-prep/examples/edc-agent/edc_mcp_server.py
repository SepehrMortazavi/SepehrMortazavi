"""MCP server that gives an AI agent controlled access to a dataspace through a real EDC connector.

The agent sees two tools. Everything else stays in ordinary code on the consumer's side:
the connector address, the negotiation, the transfer, the data plane token, the agent's mandate
and the audit log. The model can ask for anything; this code decides what is carried out.

Run as a stdio MCP server:  python edc_mcp_server.py
"""
import json
import pathlib
import time

from mcp.server.mcpserver import MCPServer      # mcp >= 2.0 (in 1.x: FastMCP)

from edc_client import Consumer

connector = Consumer("http://localhost:29193/management", provider_id="provider",
                     provider_dsp_url="http://localhost:19194/protocol/2025-1")

# What our organization allows its agent to agree to without asking a human.
AGENT_MANDATE = {"allowed_purposes": {"production-planning"}}
AUDIT_LOG = pathlib.Path(__file__).with_name("audit_log.jsonl")

mcp = MCPServer("dataspace")


def audit(**entry):
    with AUDIT_LOG.open("a") as f:
        f.write(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%S"), **entry}) + "\n")


def offered_datasets():
    return [d for d in connector.catalog() if d.get("edc:purpose")]


@mcp.tool()
def search_catalog() -> str:
    """List the datasets our supplier offers to our company in the dataspace, with the purpose
    each one may be used for. Call this before request_data."""
    return json.dumps([{"dataset_id": d["@id"], "name": d.get("edc:name"),
                        "allowed_purpose": d["edc:purpose"],
                        "transfer_formats": [x["format"] for x in d["distribution"]]}
                       for d in offered_datasets()])


@mcp.tool()
def request_data(dataset_id: str, purpose: str, item: str = "") -> str:
    """Negotiate a contract for a dataset and fetch its data through the connector.
    `purpose` states what the data will be used for. `item` optionally selects one entry,
    for example a part number. Returns the data and the agreement it was obtained under."""
    dataset = next((d for d in offered_datasets() if d["@id"] == dataset_id), None)
    if dataset is None:
        audit(tool="request_data", dataset=dataset_id, purpose=purpose, decision="unknown dataset")
        return json.dumps({"error": "dataset is not offered to our company"})
    allowed = dataset["edc:purpose"]
    refusal = None
    if purpose != allowed:
        refusal = f"stated purpose '{purpose}' does not match the offer's purpose '{allowed}'"
    elif allowed not in AGENT_MANDATE["allowed_purposes"]:
        refusal = f"the agent has no mandate to accept contracts for purpose '{allowed}'"
    if refusal:
        audit(tool="request_data", dataset=dataset_id, purpose=purpose, decision="refused: " + refusal)
        return json.dumps({"error": "human approval required", "reason": refusal})

    negotiation, states = connector.negotiate(dataset)
    if negotiation["state"] != "FINALIZED":
        audit(tool="request_data", dataset=dataset_id, purpose=purpose, decision="negotiation " + negotiation["state"])
        return json.dumps({"error": "negotiation " + negotiation["state"]})
    agreement_id = negotiation["contractAgreementId"]
    transfer_id, edr, _ = connector.transfer_pull(agreement_id)
    status, data = connector.fetch(edr, "/" + item if item else "")
    audit(tool="request_data", dataset=dataset_id, purpose=purpose, decision="accepted",
          agreement=agreement_id, transfer=transfer_id, http_status=status)
    return json.dumps({"data": data,
                       "provenance": {"provider": connector.provider_id, "agreement_id": agreement_id,
                                      "negotiation_states": states, "allowed_purpose": allowed}})


if __name__ == "__main__":
    mcp.run()
