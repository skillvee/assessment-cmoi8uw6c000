from app.utils.dispatcher import dispatcher
from app.services.llm import anthropic_client
import pandas as pd
import json

@dispatcher.register_validator(name="business_rules_validator")
async def validate_business_rules(df: pd.DataFrame):
    """
    Validates the dataset against business logic using Claude.
    Returns a dict with 'valid' (bool) and 'errors' (list).
    """
    if df.empty:
        return {"valid": True, "errors": []}

    # TODO: Implement validation logic using anthropic_client
    # The validator should check for:
    # 1. Net sales non-negative
    # 2. Future dates
    # 3. Invalid discounts
    
    return {"valid": True, "errors": []}