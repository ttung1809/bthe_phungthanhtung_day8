from decimal import Decimal

from pydantic import BaseModel


class BookCreate(BaseModel):
    code: str
    title: str
    price: Decimal
    pages: int


class BookResponse(BookCreate):
    id: int

    model_config = {
        "from_attributes": True
    }