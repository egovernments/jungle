# Building blocks
## Services
| Service | Reuse, Change or New | For the feature |
|---|---|---|
| payment-service | Change | a receipt endpoint reading the payment it owns |
| pdf-service | Reuse | renders the receipt from a template |
| user-service | Reuse | resolves the caller's roles and office |
## Boundaries and data
payment-service owns payments and AC-1 to AC-4; it calls pdf-service to render and user-service for roles.
## Threat model
The new endpoint could leak another citizen's receipt: payment-service checks the payer or office before rendering.
## Scalability
About 15 receipts an hour; pdf-service already renders bills at a higher rate.
## Open questions
None.
