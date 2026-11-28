from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel

app = FastAPI(title="Inventory API of Company A")

class Part(BaseModel):          # the data model (schema) of one part
    id: str
    name: str
    quantity: int

DB = {"P-100": Part(id="P-100", name="Bremsscheibe", quantity=42)}  # stand-in for a database
API_KEY = "secret-key-of-B"

def check_key(x_api_key: str | None):
    if x_api_key is None:
        raise HTTPException(status_code=401, detail="who are you? (no key)")
    if x_api_key != API_KEY:
        raise HTTPException(status_code=403, detail="known request, but not allowed")

@app.get("/parts/{part_id}")                     # READ one resource
def read_part(part_id: str, x_api_key: str | None = Header(default=None)):
    check_key(x_api_key)
    if part_id not in DB:
        raise HTTPException(status_code=404, detail="part not found")
    return DB[part_id]

@app.post("/parts", status_code=201)             # CREATE a new resource
def create_part(part: Part, x_api_key: str | None = Header(default=None)):
    check_key(x_api_key)
    if part.id in DB:
        raise HTTPException(status_code=409, detail="part already exists")
    DB[part.id] = part
    return part
