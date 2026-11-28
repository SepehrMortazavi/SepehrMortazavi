from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class Customer(BaseModel):
    vat_id: str = Field(max_length=20)                       # NOT NULL (required), VARCHAR(20)
    name: str = Field(min_length=1, max_length=200)
    country_code: str = Field(pattern=r"^[A-Z]{2}$")          # CHECK (ISO 3166-1 alpha-2)
    is_active: bool = True                                    # DEFAULT TRUE

class OrderLine(BaseModel):
    sku: str
    quantity: int = Field(gt=0)                               # CHECK (quantity > 0)
    unit_price: Decimal = Field(ge=0, max_digits=12, decimal_places=2)

class PurchaseOrder(BaseModel):
    buyer: Customer
    status: Literal["OPEN", "CONFIRMED", "SHIPPED", "CANCELLED"] = "OPEN"
    lines: list[OrderLine] = Field(min_length=1)

ok = PurchaseOrder(
    buyer=Customer(vat_id="DE123456789", name="Auto B GmbH", country_code="DE"),
    lines=[OrderLine(sku="BS-100", quantity=200, unit_price=Decimal("38.50"))],
)
print(ok.model_dump_json())

try:
    PurchaseOrder(buyer={"vat_id": "X", "name": "Bad", "country_code": "de"},
                  status="LOST", lines=[{"sku": "BS-100", "quantity": 0, "unit_price": "1.999"}])
except ValidationError as e:
    for err in e.errors():
        print(".".join(map(str, err["loc"])), "->", err["msg"])
