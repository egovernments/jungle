# implement

Stage 7 of a feature. The code that passes the approved tests, without changing them, with a code and security review. Alone, from a branch that has the tests, put intent.md and the design in changes/<id>/ and `jungle run <id> --workflow implement`.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_implement["implement<br>dev_green · check"]
    s_code_review["code_review<br>reviewer, critic"]
    s_implement --> s_code_review
    s_code_review -.->|back to| s_implement
```
