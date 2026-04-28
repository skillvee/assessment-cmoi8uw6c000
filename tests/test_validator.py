import pytest
import pandas as pd
from app.agents.validator import validate_business_rules

@pytest.mark.asyncio
async def test_validator_detects_negative_sales():
    df = pd.DataFrame([{"net_sales": -100, "event_date": "2023-01-01", "discount": 10}])
    result = await validate_business_rules(df)
    assert result["valid"] is False
    assert any("net sales" in err.lower() for err in result["errors"])

@pytest.mark.asyncio
async def test_validator_detects_future_dates():
    df = pd.DataFrame([{"net_sales": 500, "event_date": "2099-12-31", "discount": 5}])
    result = await validate_business_rules(df)
    assert result["valid"] is False
    assert any("date" in err.lower() for err in result["errors"])

@pytest.mark.asyncio
async def test_validator_detects_excessive_discount():
    df = pd.DataFrame([{"net_sales": 100, "event_date": "2023-01-01", "discount": 150}])
    result = await validate_business_rules(df)
    assert result["valid"] is False
    assert any("discount" in err.lower() for err in result["errors"])