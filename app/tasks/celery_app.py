from celery import Celery

from ..core.config import settings

celery_app = Celery(
    "worker",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=['app.tasks.worker']
)

celery_app.conf.beat_schedule = {
    "fetch-prices-every-minute": {
        "task": "app.tasks.worker.fetch_prices_task",
        "schedule": 60.0,
    },
}
celery_app.conf.timezone = "UTC"