# requirements

Stage 1 of a feature. The PRD in the intent becomes requirements.md, with acceptance criteria and non-functional requirements, critiqued, then agreed by the PM and architect.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_requirements["requirements<br>design_writer · check"]
    s_critique["critique<br>critic"]
    s_review(["review<br>human"])
    s_requirements --> s_critique
    s_critique --> s_review
    s_critique -.->|back to| s_requirements
    s_review -.->|back to| s_requirements
```
