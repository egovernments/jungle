# tasks

Stage 5 of a feature. The technical design and its tasks, design.md, critiqued, then the whole design approved by the architect and tech lead. Alone, put intent.md and the documents of stages 1-4 in changes/<id>/ and `jungle run <id> --workflow tasks`.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_tasks["tasks<br>design_writer · check"]
    s_tasks_critique["tasks_critique<br>critic"]
    s_review(["review<br>human"])
    s_tasks --> s_tasks_critique
    s_tasks_critique --> s_review
    s_tasks_critique -.->|back to| s_tasks
    s_review -.->|back to| s_tasks
```
