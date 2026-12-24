# Technical design rubric
- Traceable: every UC-n and every AC-n is delivered by a task.
- Task size: each task touches one service and fits one PR, small enough to review in an hour.
- Order: tasks are in an order they can be built in, each building on the ones before it.
- Rollout: data migration, backward compatibility and rollback are covered.
- Observability: each UC-n has the logs, metrics and alerts to tell that it works in production.
- Matches the design before it: services as in blocks.md, the contract as in `openapi.yaml`.
