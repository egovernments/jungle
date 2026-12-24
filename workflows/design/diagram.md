# design

Stages 2-5 of a feature, from requirements.md, each its own workflow. Building blocks, the OpenAPI 3.0 spec, use cases with sequence diagrams, and the technical design with its tasks, each critiqued, then approved by the architect and tech lead at the end of tasks.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_blocks[["blocks<br>workflow blocks"]]
    s_api[["api<br>workflow api"]]
    s_flows[["flows<br>workflow flows"]]
    s_tasks[["tasks<br>workflow tasks"]]
    s_blocks --> s_api
    s_api --> s_flows
    s_flows --> s_tasks
```
