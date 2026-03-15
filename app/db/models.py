from sqlalchemy import Column, Integer, String, Float, BigInteger
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class TickerPriceORM(Base):
    __tablename__ = "ticker_prices"

    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String, index=True, nullable=False)
    price = Column(Float, nullable=False)
    timestamp = Column(BigInteger, nullable=False)