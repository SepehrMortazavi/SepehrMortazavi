"""MCP server that lets an AI agent use a dataspace connector.

The agent never sees credentials, tokens or the DSP messages. It gets two tools.
All authorization happens here, in ordinary code, not in the model:
  * the provider decides by policy and credentials (inside the mini dataspace)
  * the consumer organization limits what its own agent may agree to (AGENT_MANDATE)

Run as a stdio MCP server:  python dataspace_mcp_server.py
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "dataspace"))

from mcp.server.mcpserver import MCPServer  # noqa: E402  (mcp >= 2.0; in 1.x: FastMCP)

from mini_dataspace import Consumer, Identity, Issuer, Provider, run_until_idle  # noqa: E402

# ---- a small dataspace: one supplier, and us (car maker B) as the consumer
authority = Issuer("did:web:authority.example")
supplier = Provider(Identity("did:web:supplier-a.example"), [authority.did], "https://supplier-a.example/dsp")
supplier.create_asset("inventory-api", {"title": "Brake disc stock levels"},
                      data_source=lambda: {"BS-100": {"name": "Bremsscheibe vorne", "quantity": 42}})
supplier.create_asset("price-list", {"title": "Brake disc price list"},
                      data_source=lambda: {"BS-100": {"unit_price_eur": 38.5}})
supplier.create_policy("members-only", {"permission": [{"action": "use", "constraint": [
    {"leftOperand": "Membership", "operator": "eq", "rightOperand": "active"}]}]})
supplier.create_policy("planning", {"permission": [{"action": "use", "constraint": [
    {"leftOperand": "Region", "operator": "eq", "rightOperand": "EU"},
    {"leftOperand": "purpose", "operator": "eq", "rightOperand": "production-planning"}]}]})
supplier.create_policy("benchmarking", {"permission": [{"action": "use", "constraint": [
    {"leftOperand": "purpose", "operator": "eq", "rightOperand": "price-benchmarking"}]}]})
supplier.create_contract_definition("cd-stock", "members-only", "planning", ["inventory-api"])
supplier.create_contract_definition("cd-price", "members-only", "benchmarking", ["price-list"])

me = Identity("did:web:carmaker-b.example")
me.credentials.append(authority.issue(me.did, {"membership": "active", "region": "EU"}))
connector = Consumer(me, [authority.did], "https://carmaker-b.example")

# ---- what our organization allows its agent to agree to without a human
AGENT_MANDATE = {"allowed_purposes": {"production-planning"}, "allowed_operands": {"Region", "purpose"}}
AUDIT_LOG = []

mcp = MCPServer("dataspace")


def _purpose_of(offer):
    return next((c["rightOperand"] for rule in offer["permission"] for c in rule.get("constraint", [])
                 if c["leftOperand"] == "purpose"), None)


@mcp.tool()
def search_catalog() -> str:
    """List the datasets that suppliers offer to our company in the dataspace, with the usage
    conditions (policy) attached to each offer. Call this before request_data."""
    catalog = connector.request_catalog(supplier)
    return json.dumps([{"dataset_id": d["@id"], "title": d["title"], "provider": catalog["participantId"],
                        "required_purpose": _purpose_of(d["hasPolicy"][0]),
                        "policy": d["hasPolicy"][0]["permission"]} for d in catalog["dataset"]])


@mcp.tool()
def request_data(dataset_id: str, purpose: str) -> str:
    """Negotiate a contract for a dataset and fetch its data. `purpose` must state what the data
    will be used for. Returns the data together with the agreement it was obtained under."""
    catalog = connector.request_catalog(supplier)
    dataset = next((d for d in catalog["dataset"] if d["@id"] == dataset_id), None)
    if dataset is None:
        return json.dumps({"error": "dataset not offered to our company"})
    offer = dataset["hasPolicy"][0]
    operands = {c["leftOperand"] for rule in offer["permission"] for c in rule.get("constraint", [])}
    required = _purpose_of(offer)
    decision = None
    if purpose != required:
        decision = f"stated purpose '{purpose}' does not match the offer's purpose '{required}'"
    elif required not in AGENT_MANDATE["allowed_purposes"]:
        decision = f"the agent has no mandate to accept contracts for purpose '{required}'"
    elif not operands <= AGENT_MANDATE["allowed_operands"]:
        decision = f"offer contains conditions outside the agent's mandate: {operands}"
    AUDIT_LOG.append({"tool": "request_data", "dataset": dataset_id, "purpose": purpose,
                      "decision": decision or "accepted"})
    if decision:
        return json.dumps({"error": "human approval required", "reason": decision})
    n_id = connector.request_contract(supplier, dataset_id, offer)
    run_until_idle(supplier, connector)
    negotiation = connector.negotiations[n_id]
    if negotiation["state"] != "FINALIZED":
        return json.dumps({"error": "negotiation " + negotiation["state"], "reason": negotiation.get("reason")})
    t_id = connector.request_transfer(supplier, negotiation["agreement"]["@id"])
    run_until_idle(supplier, connector)
    response = connector.pull(t_id)
    return json.dumps({"data": response.json(),
                       "provenance": {"provider": catalog["participantId"],
                                      "agreement_id": negotiation["agreement"]["@id"],
                                      "allowed_use": offer["permission"]}})


if __name__ == "__main__":
    mcp.run()
