from fastapi.testclient import TestClient
from inventory_api import app
c = TestClient(app)
h = {"X-API-Key": "secret-key-of-B"}
print(c.get("/parts/P-100", headers=h).status_code, c.get("/parts/P-100", headers=h).json())
print(c.get("/parts/P-100").status_code)
print(c.get("/parts/P-100", headers={"X-API-Key": "wrong"}).status_code)
print(c.get("/parts/P-999", headers=h).status_code)
r = c.post("/parts", json={"id": "P-200", "name": "Zündkerze", "quantity": 7}, headers=h); print(r.status_code, r.json())
print(c.post("/parts", json={"id": "P-200", "name": "x", "quantity": 1}, headers=h).status_code)
print(c.post("/parts", json={"id": "P-300", "name": "x", "quantity": "many"}, headers=h).status_code)
