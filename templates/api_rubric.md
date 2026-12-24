# API rubric
- Standard: `openapi.yaml` is valid OpenAPI 3.0.
- Consistent: names, paths, paging, error shape and versioning match the repo's existing APIs.
- Breaking changes: every change to an existing operation that breaks a client is in *Breaking changes*, with a migration.
- Examples: every operation has a request example, a success response example and its error responses.
- Coverage: every AC-n that a client reaches through the API has an operation.
