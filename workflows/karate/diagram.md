# karate

Stage 8 of a feature. One Karate scenario per use case in flows.md, with data from openapi.yaml, critiqued. Alone, from a branch that has the code, put intent.md, flows.md and openapi.yaml in changes/<id>/ and `jungle run <id> --workflow karate`.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_karate["karate<br>karate_writer · check"]
    s_karate_critique["karate_critique<br>critic"]
    s_karate --> s_karate_critique
    s_karate_critique -.->|back to| s_karate
```
