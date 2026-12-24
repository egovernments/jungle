# build

Stages 6-8 of a feature, from the approved design, each its own workflow. Failing unit tests for every AC-n, approved by the developer before any code; the code that passes them, with a code and security review; then one Karate scenario per use case.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_tests[["tests<br>workflow tests"]]
    s_implement[["implement<br>workflow implement"]]
    s_karate[["karate<br>workflow karate"]]
    s_tests --> s_implement
    s_implement --> s_karate
```
