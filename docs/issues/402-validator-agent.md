# Task #402: Implement Logical Data Validation

**Status**: Open  
**Assignee**: New Hire  

## Description
We are receiving reports of 'impossible' data in the dashboard (e.g., negative net sales). The QueryAgent is doing its job correctly at the SQL level, but we lack a sanity check layer.

## Action Items
1. Implement the `ValidatorAgent` in `app/agents/validator.py`.
2. Ensure it handles common LLM timeouts and data parsing errors.
3. Register it in the dispatcher.
4. Update `app/agents/orchestrator.py` to call the validation flow.

Refer to the discussion in the GitHub issue for specific business rules.