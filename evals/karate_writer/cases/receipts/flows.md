# Use cases
## Use cases
### UC-1: citizen downloads a receipt
Calls getPaymentReceipt; covers AC-1 and AC-2. Failure paths: another citizen's payment (403), unknown payment (404).
```mermaid
sequenceDiagram
    Citizen->>payment-service: GET /payments/{paymentId}/receipt
    payment-service->>user-service: roles and office of the caller
    payment-service->>pdf-service: render receipt
    payment-service-->>Citizen: 200 application/pdf
```
### UC-2: counter employee downloads a receipt
Calls getPaymentReceipt; covers AC-3 and AC-4. Failure paths: payment at another office (403), cancelled payment (404).
```mermaid
sequenceDiagram
    Employee->>payment-service: GET /payments/{paymentId}/receipt
    payment-service->>user-service: roles and office of the caller
    payment-service->>pdf-service: render receipt
    payment-service-->>Employee: 200 application/pdf
```
## Open questions
None.
