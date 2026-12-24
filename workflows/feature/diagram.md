# feature

A feature from PRD to reviewed code, on one change. Runs requirements, design and build in turn; each also runs alone. `jungle run "<PRD or its path>" --workflow feature`.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_requirements[["requirements<br>workflow requirements"]]
    s_design[["design<br>workflow design"]]
    s_build[["build<br>workflow build"]]
    s_requirements --> s_design
    s_design --> s_build
```
