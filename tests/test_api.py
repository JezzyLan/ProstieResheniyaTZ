import pytest
from fastapi.testclient import TestClient
from app.api.endpoints import router
from fastapi import FastAPI

app = FastAPI()
app.include_router(router)

client = TestClient(app)

def test_get_all_prices_missing_ticker():
    response = client.get("/prices/all")
    assert response.status_code == 422

def test_get_all_prices_not_found():
    response = client.get("/prices/all?ticker=unknown_coin")
    assert response.status_code == 404

def test_get_latest_price_missing_ticker():
    response = client.get("/prices/latest")
    assert response.status_code == 422