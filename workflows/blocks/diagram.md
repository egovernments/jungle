# blocks

Stage 2 of a feature. The building blocks, blocks.md, from requirements.md, critiqued. Alone, put intent.md and requirements.md in changes/<id>/ and `jungle run <id> --workflow blocks`.

<!-- Generated from workflow.yaml by `jungle check <workflow.yaml> --mermaid`; `jungle check` fails when it doesn't match. -->

```mermaid
flowchart TD
    s_blocks["blocks<br>design_writer · check"]
    s_blocks_critique["blocks_critique<br>critic"]
    s_blocks --> s_blocks_critique
    s_blocks_critique -.->|back to| s_blocks
```
