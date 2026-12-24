# Unit tests rubric
- Criteria: every AC-n has at least one test named with it.
- Failure cases: each failure path in flows.md has a test.
- Right reason: each test fails because the behaviour is missing, not because of a typo, a setup error or a broken import.
- Behaviour: tests assert what the code does through its interface, not how it does it.
- Spec data: request and response data come from `openapi.yaml`'s examples where an operation is under test.
