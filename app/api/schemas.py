from pydantic import BaseModel
from typing import List

class PriceResponseSchema(BaseModel):
    ticker: str
    price: float
    timestamp: int

    class Config:
        from_attributes = True

class PriceListResponseSchema(BaseModel):
    data: List[PriceResponseSchema]