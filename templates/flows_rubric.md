# Use cases rubric
- Coverage: every operation in `openapi.yaml` is called by at least one UC-n, and every AC-n is covered by one.
- Failure paths: each UC-n shows validation, authorisation and downstream failures, and what the caller gets back.
- Participants: every participant in a diagram is a service in blocks.md or the code, and calls only operations that exist.
- Diagrams match the spec: paths, operations and payloads are the ones in `openapi.yaml`.
