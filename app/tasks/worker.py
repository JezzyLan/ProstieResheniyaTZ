import asyncio
import logging

from .celery_app import celery_app
from ..services.deribit_client import DeribitClient
from ..db.session import SessionLocal
from ..db.models import TickerPriceORM


logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

async def fetch_and_save():
    client = DeribitClient()
    tickers = ["btc_usd", "eth_usd"]
    db = SessionLocal()

    for ticker in tickers:
        try:
            data = await client.get_price(ticker)
            new_price = TickerPriceORM(
                ticker=data["ticker"],
                price=data["price"],
                timestamp=data["timestamp"]
            )
            db.add(new_price)
            logger.info(f"Successfully fetched and prepared data for {ticker}: {data['price']}")
        except Exception as e:
            logger.error(f"Error fetching price for {ticker}: {e}")

    try:
        db.commit()
        logger.info("Transaction committed to DB successfully.")
    except Exception as e:
        logger.error(f"Error saving to DB: {e}")
        db.rollback()
    finally:
        db.close()

@celery_app.task
def fetch_prices_task():
    logger.info("Starting scheduled price fetch task...")
    asyncio.run(fetch_and_save())