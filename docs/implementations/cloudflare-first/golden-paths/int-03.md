# INT-03 — Enterprise database integration

Status: draft | Owner: unassigned

## Applicability
Connect to PostgreSQL, MySQL; SQL Server via suitable external connector/API. Choose this pattern only when the business hypothesis and constraints justify it. Prefer deterministic automation where rules suffice.

## Cloudflare-first service selection
Hyperdrive or database-specific connectors. Validate service availability, limits, customer policy and cost before selecting resources. Services listed are candidates, not mandatory dependencies.

## Implementation sequence
1. [R06 — Enterprise connector](../recipes/r06.md)
2. [R02 — Configure bindings and local data](../recipes/r02.md)
3. [R07 — Identity, secrets and threat model](../recipes/r07.md)
4. [R08 — Telemetry, cost and service objectives](../recipes/r08.md)
5. [R09 — Controlled release and rollback](../recipes/r09.md)
6. [R14 — Business acceptance and benefits](../recipes/r14.md)
7. [R15 — Provision and register in Backstage](../recipes/r15.md)

## Acceptance
Agree use-case-specific success thresholds before experimentation. Complete applicable recipe verification, business acceptance, security review and rollback readiness. Record omitted or substituted steps in an ADR.

## Promotion
Assign a plane owner and link a reviewed reference implementation, tests, operational runbook and business evidence before marking validated. No implementation evidence is included in this draft.
