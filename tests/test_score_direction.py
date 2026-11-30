"""Regression test added after the bad release drill (Lesson 6.7): the score must point the right way."""
import pytest
from fastapi.testclient import TestClient

from main import app

SAFE = {"amount_usd": 1500, "term_months": 12, "monthly_income_usd": 350.0, "previous_loans": 1, "late_payments": 0}
RISKY = {"amount_usd": 4800, "term_months": 6, "monthly_income_usd": 250.0, "previous_loans": 0, "late_payments": 3}


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


def test_safe_applicant_is_low_risk(client):
    body = client.post("/api/v1/predictions", json=SAFE).json()
    assert body["default_probability"] < 0.2          # about 0.1 with the 1.0.0 model
    assert body["risk_band"] == "low"


def test_risky_applicant_is_high_risk(client):
    body = client.post("/api/v1/predictions", json=RISKY).json()
    assert body["default_probability"] > 0.5          # about 0.99 with the 1.0.0 model
    assert body["risk_band"] == "high"


def test_riskier_applicant_scores_higher(client):
    safe = client.post("/api/v1/predictions", json=SAFE).json()["default_probability"]
    risky = client.post("/api/v1/predictions", json=RISKY).json()["default_probability"]
    assert risky > safe
