# flows

Stage 4 of a feature. The use cases with sequence diagrams, flows.md, covering every operation in openapi.yaml, critiqued. Alone, put intent.md, requirements.md, blocks.md, api.md and openapi.yaml in changes/<id>/ and `jungle run <id> --workflow flows`.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_flows["flows<br>design_writer · check"]
    s_flows_critique["flows_critique<br>critic"]
    s_flows --> s_flows_critique
    s_flows_critique -.->|back to| s_flows
```
