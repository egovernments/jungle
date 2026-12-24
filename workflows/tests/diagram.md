# tests

Stage 6 of a feature. Failing unit tests for every AC-n in requirements.md, critiqued, then approved by the developer before any code. Alone, put intent.md and the approved design in changes/<id>/ and `jungle run <id> --workflow tests`.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_tests["tests<br>dev_red · check"]
    s_tests_critique["tests_critique<br>critic"]
    s_review(["review<br>human"])
    s_tests --> s_tests_critique
    s_tests_critique --> s_review
    s_tests_critique -.->|back to| s_tests
    s_review -.->|back to| s_tests
```
