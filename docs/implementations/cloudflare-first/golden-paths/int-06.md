# INT-06 — Specialist Python execution

Status: draft | Owner: unassigned

## Applicability
Connect to Python libraries, data science workloads. Choose this pattern only when the business hypothesis and constraints justify it. Prefer deterministic automation where rules suffice.

## Cloudflare-first service selection
Containers, Sandboxes. Validate service availability, limits, customer policy and cost before selecting resources. Services listed are candidates, not mandatory dependencies.

## Implementation sequence
1. [R13 — External compute adapter](../recipes/r13.md)
2. [R07 — Identity, secrets and threat model](../recipes/r07.md)
3. [R08 — Telemetry, cost and service objectives](../recipes/r08.md)
4. [R09 — Controlled release and rollback](../recipes/r09.md)
5. [R14 — Business acceptance and benefits](../recipes/r14.md)
6. [R15 — Provision and register in Backstage](../recipes/r15.md)

## Acceptance
Agree use-case-specific success thresholds before experimentation. Complete applicable recipe verification, business acceptance, security review and rollback readiness. Record omitted or substituted steps in an ADR.

## Promotion
Assign a plane owner and link a reviewed reference implementation, tests, operational runbook and business evidence before marking validated. No implementation evidence is included in this draft.
