"""The supplier's internal system: a tiny HTTP service with stock levels and prices.

It is only reachable from the supplier's own data plane. Other companies never call it directly.
Run:  python backend.py 8765
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

DATA = {
    "/stock": {"BS-100": {"name": "Bremsscheibe vorne", "quantity": 42},
               "BS-200": {"name": "Bremsscheibe hinten", "quantity": 17}},
    "/prices": {"BS-100": {"unit_price_eur": 38.5}, "BS-200": {"unit_price_eur": 31.0}},
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?")[0].rstrip("/")
        body = DATA.get(path)
        for prefix, table in DATA.items():                 # /stock/BS-100 -> one entry
            if path.startswith(prefix + "/"):
                body = table.get(path[len(prefix) + 1:])
        payload = json.dumps(body if body is not None else {"error": "not found"}).encode()
        self.send_response(200 if body is not None else 404)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8765), Handler).serve_forever()
