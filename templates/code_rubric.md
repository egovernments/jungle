# Code and security rubric
- Design: the change does what design.md says for each service, and its API matches `openapi.yaml`.
- Conventions: it follows the repo's existing patterns, with no speculative abstraction.
- Observability: the logs, metrics and alerts in design.md are in the code.
- OWASP: no injection, broken access control, broken authentication, sensitive data exposure, insecure deserialisation or server-side request forgery.
- Secrets: no keys, passwords or tokens in code, config or tests.
- Dependencies: each new one is needed, maintained, and has no known vulnerability.
