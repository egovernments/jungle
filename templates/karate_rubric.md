# Karate scenarios rubric
- One per use case: every UC-n in flows.md has a scenario named with its ID.
- Negative cases: each failure path in flows.md has a scenario.
- Spec data: requests and expected responses come from `openapi.yaml`'s examples, not invented values.
- Assertions: each scenario checks the status and the response's shape, not just that a call returned.
- Environment: base URLs and credentials come from `karate-config.js` or the environment, never hard-coded.
