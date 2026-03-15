from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from ..db.models import TickerPriceORM
from .schemas import PriceResponseSchema
from .dependencies import get_db


router = APIRouter(prefix="/prices", tags=["prices"])

@router.get("/all", response_model=List[PriceResponseSchema])
def get_all_prices(ticker: str = Query(...), db: Session = Depends(get_db)):
    prices = db.query(TickerPriceORM).filter(TickerPriceORM.ticker == ticker).all()
    if not prices:
        raise HTTPException(status_code=404, detail="Ticker not found")
    return prices

@router.get("/latest", response_model=PriceResponseSchema)
def get_latest_price(ticker: str = Query(...), db: Session = Depends(get_db)):
    price = db.query(TickerPriceORM).filter(TickerPriceORM.ticker == ticker)\
        .order_by(TickerPriceORM.timestamp.desc()).first()
    if not price:
        raise HTTPException(status_code=404, detail="Ticker not found")
    return price

@router.get("/filter", response_model=List[PriceResponseSchema])
def get_filtered_prices(
    ticker: str = Query(...),
    start_ts: int = Query(...),
    end_ts: int = Query(...),
    db: Session = Depends(get_db)
):
    prices = db.query(TickerPriceORM).filter(
        TickerPriceORM.ticker == ticker,
        TickerPriceORM.timestamp >= start_ts,
        TickerPriceORM.timestamp <= end_ts
    ).all()
    return prices