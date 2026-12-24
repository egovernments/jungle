# Requirements
## Problem
Citizens call the help desk for copies of receipts, about 400 calls a month.
## Scope
Download a PDF receipt for one payment. Out of scope: bulk download, email delivery.
## Acceptance criteria
- AC-1: a citizen downloads the PDF receipt of a payment they made.
- AC-2: a citizen asking for another citizen's receipt gets 403.
- AC-3: a counter employee downloads the receipt of a payment made at their office.
- AC-4: a cancelled payment's receipt request gets 404.
## Non-functional requirements
- NFR-1: p95 under 2 s for a receipt PDF.
- NFR-2: only the payer and employees of the paying office can read a receipt.
## Conflicts with current behaviour
None found.
## Open questions
None.
