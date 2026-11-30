"""API key protection (Lesson 6.6): /api/ routes need X-API-Key when API_KEY is set; /health stays open."""
import pytest
from fastapi.testclient import TestClient

import main

GOOD = {"amount_usd": 1500, "term_months": 12, "monthly_income_usd": 350.0, "previous_loans": 1, "late_payments": 0}


@pytest.fixture
def secured(monkeypatch):
    monkeypatch.setattr(main, "API_KEY", "test-key")
    with TestClient(main.app) as c:
        yield c


def test_health_is_open_without_a_key(secured):
    assert secured.get("/health").status_code == 200


def test_api_without_key_is_401(secured):
    assert secured.post("/api/v1/predictions", json=GOOD).status_code == 401


def test_api_with_wrong_key_is_401(secured):
    assert secured.get("/api/v1/applications", headers={"X-API-Key": "wrong"}).status_code == 401


def test_api_with_key_is_200(secured):
    assert secured.post("/api/v1/predictions", json=GOOD, headers={"X-API-Key": "test-key"}).status_code == 200
