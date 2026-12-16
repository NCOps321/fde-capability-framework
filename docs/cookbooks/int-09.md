# INT-09 — External telemetry and evaluation

Status: draft; vendor-neutral pattern. Owner: unassigned.

## Applicability
Connect to Grafana, Datadog, LangSmith, Braintrust, Langfuse, HoneyHive. Choose this pattern only when the business hypothesis and constraints justify it. Prefer deterministic automation where rules suffice.

## Required capabilities and acceptance
Select applicable contracts from [the six planes](../architecture/planes.md). Agree the business baseline, target, data permissions, failure behaviour, cost ceiling and human review before experimentation. Use the [delivery playbook](../playbooks/FDE-Delivery-Playbook.md) and [governance playbook](../playbooks/governance-assurance.md). Test representative normal, edge and failure cases; demonstrate the outcome to the business owner. Document deviations in an ADR.

## Implementation profiles
- [Cloudflare First golden path](../implementations/cloudflare-first/golden-paths/int-09.md) — draft, not certified.
- [Alternative implementation template](../implementations/implementation-template.md) — map contracts and supply equivalent evidence.
