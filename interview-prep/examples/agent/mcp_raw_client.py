"""Talk to the MCP server by hand, to see the real JSON-RPC 2.0 messages on stdio.

Run:  python mcp_raw_client.py
"""
import json
import pathlib
import subprocess
import sys

server = subprocess.Popen([sys.executable, "-W", "ignore", str(pathlib.Path(__file__).with_name("dataspace_mcp_server.py"))],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)


def send(message, expect_reply=True):
    print(">>>", json.dumps(message))
    server.stdin.write(json.dumps(message) + "\n")      # one JSON object per line
    server.stdin.flush()
    if expect_reply:
        reply = json.loads(server.stdout.readline())
        text = json.dumps(reply)
        print("<<<", text if len(text) < 900 else text[:900] + " ...")
        return reply


send({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
    "protocolVersion": "2025-06-18", "capabilities": {},
    "clientInfo": {"name": "raw-client", "version": "0.1"}}})
send({"jsonrpc": "2.0", "method": "notifications/initialized"}, expect_reply=False)
send({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
send({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
      "params": {"name": "search_catalog", "arguments": {}}})
send({"jsonrpc": "2.0", "id": 4, "method": "tools/call",
      "params": {"name": "request_data", "arguments": {"dataset_id": "price-list", "purpose": "price-benchmarking"}}})
server.terminate()
