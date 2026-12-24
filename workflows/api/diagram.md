# api

Stage 3 of a feature. The API, api.md and its OpenAPI 3.0 openapi.yaml, from requirements.md and blocks.md, critiqued. Alone, put intent.md and those two in changes/<id>/ and `jungle run <id> --workflow api`.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_api["api<br>design_writer · check"]
    s_api_critique["api_critique<br>critic"]
    s_api --> s_api_critique
    s_api_critique -.->|back to| s_api
```
