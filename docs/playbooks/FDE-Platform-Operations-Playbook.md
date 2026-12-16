# FDE Platform Operations Playbook

> V2 adoption note: this retained V1 playbook uses Cloudflare First examples. The capability framework is vendor-neutral; substitute tooling through the [six-plane model](../architecture/planes.md). Local authority and evidence take precedence.

**Version:** 1.0 | **Date:** 16 December 2026 | **Status:** Proposed operating standard

**Owner:** FDE Manager with designated platform plane owners  
**Companions:** [Manager](FDE-Manager-Playbook.md) · [Delivery](FDE-Delivery-Playbook.md) · [Engineering](FDE-Playbook-v1.1.md)

## 1. Purpose

Operate Cloudflare-first business capabilities as reliable, secure, cost-effective services. Maintain the shared platform as an internal product so FDEs can deliver safely through self-service golden paths rather than depending on manual provisioning or a central operations bottleneck.

The six planes are logical ownership domains, not six separate teams. Cloudflare is the primary platform; external services remain governed dependencies through the Integration Plane.

## 2. Operating model and ownership

```mermaid
flowchart TD
 M[FDE Manager: investment and risk escalation] --> O[Primary and secondary plane owners]
 O --> C[Control]
 O --> R[Runtime]
 O --> D[Data]
 O --> I[Integration]
 O --> S[Security]
 O --> G[Management]
 C & R & D & I & S & G --> P[Shared golden paths and platform services]
 P --> A[Business applications and operational owners]
 A -->|Incidents, feedback, usage and outcomes| M
```

| Role | Accountability |
|---|---|
| FDE Manager | Platform roadmap, capacity, service priorities, escalation and budget |
| Primary plane owner | Standards, health, changes, backlog, runbooks and specialist support |
| Secondary plane owner | Backup coverage, peer review and knowledge continuity |
| Application service owner / Lead FDE | Application reliability, instrumentation and remediation |
| Business operational owner | Process continuity, user communications and business impact |
| Security / data authority | Policy, incident escalation and risk acceptance within authority |
| External service owner / vendor | Contracted dependency support and recovery |

Assign named primary and secondary owners in Backstage. Define support hours and escalation coverage explicitly; do not assume 24/7 staffing.

## 3. Six-plane operating responsibilities

| Plane | Cloudflare-first scope | Operational responsibilities |
|---|---|---|
| Control | API, Wrangler, Terraform, Workers Builds | Provisioning, environment inventory, deployment policy, drift, credentials used by CI |
| Runtime | Workers, Pages/assets, Containers, Durable Objects, Workflows, Queues, Workers AI, Agents SDK | Availability, latency, quotas, workflow failures, agent bounds, rollout and rollback |
| Data | D1, R2, KV, Vectorize, AI Search, Pipelines | Classification, access, migrations, backups, retention, ingestion freshness, restore tests |
| Integration | Tunnel, Workers VPC, Hyperdrive, service bindings, MCP, DNS | Connectivity, API contracts, certificates, external dependencies, retries and reconciliation |
| Security | Access, Gateway, WAF, API Shield, Secrets Store, API tokens | Identity lifecycle, least privilege, secrets rotation, threat monitoring, incident containment |
| Management | Logs, tracing, Logpush, Analytics Engine, AI Gateway, audit and usage analytics | SLOs, incident coordination, dashboards, FinOps, service reviews and evidence |

Backstage and GitHub provide catalogue and delivery interfaces. Some controls require custom tooling or external services; the Engineering Playbook remains the authoritative service mapping.

## 4. Service catalogue and onboarding

Every production application and shared service needs a catalogue record before handover. Store metadata in version-controlled catalogue descriptors and runbooks in TechDocs. Never store credentials or sensitive payloads in catalogue files.

```yaml
service_id: example-service
initiative_id: FDE-XXX
owner: TBD
secondary_owner: TBD
business_operational_owner: TBD
plane_owners: []
criticality: TBD
repository: TBD
environments: []
cloudflare_resources: []
external_dependencies: []
data_classification: TBD
support_hours: TBD
escalation_route: TBD
slo_and_measurement_window: TBD
rto_and_rpo: TBD
runbook_url: TBD
dashboards: []
alert_routes: []
rollback_and_restore_procedures: TBD
cost_centre_and_budget: TBD
last_recovery_test: TBD
```

Suggested service tiers: critical (material business interruption), important (significant disruption with workaround), and standard (limited impact). Sponsor and manager approve the tier, support hours, recovery targets and cost implications.

## 5. Operational readiness gate

Before production acceptance, verify ownership and backup coverage; environment and secret separation; security approval; service-level indicators (SLIs) and alert routing; restore and rollback strategy; capacity and cost limits; dependency contacts; incident runbook; business fallback; and evidence of acceptance tests. Record exceptions with owner, expiry and approval. Block release when critical controls are missing.

## 6. Observability and reliability

Instrument user journeys and business transactions, not just Worker requests. Correlate request, workflow and transaction IDs across Cloudflare and external providers. Collect structured logs, traces, metrics and audit events; redact sensitive inputs and model prompts by default. Set retention and access according to policy. Verify telemetry completeness, sampling and alert delivery.

| SLI | Measurement |
|---|---|
| Availability | Successful eligible requests / eligible requests |
| Latency | p95 end-to-end response time by workflow |
| Processing reliability | Completed valid transactions / accepted transactions |
| Queue health | Oldest message age, backlog and dead-letter volume |
| Data freshness | Time since last valid ingestion or synchronisation |
| AI quality | Accepted/correct outputs on representative sampled or evaluation cases |
| Integration integrity | Reconciliation mismatches, failed writes and duplicate transactions |
| Cost | Spend and cost per successful business task |

Define service-level objectives (SLOs) per service, with window, exclusions, owner and alert thresholds. Example only: 99.5% successful eligible requests over 30 days, p95 latency under an agreed limit, and queue age below the business deadline. For a request-based 99.5% SLO, the error budget is 0.5% of eligible requests. Track burn rate over short and long windows; if budget is exhausted, prioritise reliability and restrict risky changes. Low-volume services may need synthetic checks and absolute failure alerts.

## 7. Incident management

| Severity | Illustrative impact | Response |
|---|---|---|
| SEV1 | Critical business outage, material data exposure or unsafe AI action | Activate incident coordination immediately when detected within agreed coverage; notify manager and relevant authorities |
| SEV2 | Major degradation or blocked important workflow | Assign incident lead, mitigate, communicate and escalate if impact grows |
| SEV3 | Limited degradation with workaround | Track in engineering backlog and resolve within agreed support targets |
| SEV4 | Minor defect or improvement | Prioritise through normal backlog |

Security/privacy incidents follow organisational notification and legal procedures, regardless of operational severity. Response and communication targets must be agreed per service and coverage model.

```mermaid
flowchart LR
 A[Detect and triage] --> B[Assign incident lead and assess impact]
 B --> C[Contain or mitigate]
 C --> D[Recover and reconcile]
 D --> E[Verify service and communicate]
 E --> F[Review root causes and actions]
 F --> G[Improve runbooks and golden paths]
```

### Incident record template

```markdown
Incident ID / severity / service:
Detected at / incident lead:
Business impact and affected users:
Known facts and unknowns:
Mitigation / rollback / containment:
Communications and next checkpoint:
Recovery verification and reconciliation:
Root causes and contributing factors:
Actions / owners / due dates:
Golden path improvements:
```

Preserve evidence. Avoid logging secrets or personal data in incident tickets. Use a blameless review for significant incidents and track corrective actions to closure.

## 8. Operational runbooks

| Trigger | First checks and mitigation | Recovery evidence |
|---|---|---|
| Worker errors or latency | Inspect revision, traces, upstream dependencies and quotas; disable feature or roll back safe code revision | Smoke tests, SLO recovery and business verification |
| Workflow/queue backlog | Check consumer health, retry policy, upstream limits and dead letters; pause unsafe consumers if needed | Backlog drains, messages reconciled, no duplicate writes |
| AI quality regression | Check model/prompt/config changes, evaluation failures and retrieval freshness; revert configuration or route to human review | Held-out evaluation and accepted live sample |
| Model outage or rate limit | Check provider health, gateway errors and budgets; use approved fallback or queue/manual mode | Successful requests, cost and quality verified |
| Database or migration failure | Stop unsafe writes, assess schema and recovery point, follow tested restore/forward-fix plan | Integrity checks and business transaction reconciliation |
| Enterprise integration outage | Check Tunnel/VPC, credentials, DNS, API health and contract; queue only if safe | Connectivity restored, replay and reconciliation verified |
| Suspected credential compromise | Notify security, contain access, revoke/rotate affected credentials, preserve evidence | Access tests, audit review and security approval |
| Unexpected spend | Identify service/tenant/model, throttle or suspend noncritical workloads within authority | Spend trend normalised, cause addressed and budget reviewed |

Each service runbook must add exact resource identifiers, authorised procedures, owners, dashboards and escalation contacts. Never blindly replay messages or roll back incompatible schema changes.

## 9. Change, release and configuration management

Use GitHub PRs, CI/CD and versioned configuration as the normal change path. Standard changes use pre-approved golden paths; higher-risk changes require documented review and release approval. Emergency changes prioritise containment but must be recorded, reviewed and reconciled into source control afterwards.

- Validate infrastructure drift, secrets references, bindings, route configuration and environment separation.
- Test migrations for backward compatibility or plan downtime/recovery explicitly.
- Version model IDs, prompts, tool definitions, retrieval configuration and evaluation datasets.
- Treat model/provider substitutions as changes requiring quality and privacy review.
- Capture deployment revision, approver, tests, rollback instructions and post-release verification.
- Review platform service deprecations, dependency updates and capacity limits regularly.

## 10. Data protection, backup and disaster recovery

Define recovery time objective (RTO) and recovery point objective (RPO) per service with business owners. Inventory authoritative data, derived data, workflow state, object storage, configuration and external dependencies. Cloudflare-managed durability does not replace a business recovery plan.

| Asset | Recovery approach to validate |
|---|---|
| D1 | Available Time Travel/export mechanisms, retention, schema and restore procedures |
| R2 | Approved backup/copy strategy, retention, object integrity and recovery access |
| KV | Rebuild from authoritative configuration/data or approved export |
| Durable Objects / workflow state | Application-specific state recovery and transaction reconciliation |
| Vectorize / AI Search | Rebuild indexes from authorised source content and versioned ingestion |
| Infrastructure and code | GitHub/IaC, configuration exports and documented credential recovery |
| External databases and SaaS | Provider recovery arrangements and business fallback |

Validate actual feature availability, plan limits and residency before promising recovery. Test restores in isolated environments and record observed recovery time, data loss and gaps. Establish a business continuity procedure for Cloudflare or critical provider outages. Avoid multi-cloud duplication unless business continuity requirements justify cost and complexity.

## 11. Security and AI governance

Maintain least-privilege identities, service tokens, environment boundaries, tenant isolation, dependency scanning and threat models. Use Access/WAF/Gateway and other controls according to workload needs. Rotate secrets on a risk-based schedule and revoke access promptly when roles change. Review audit coverage rather than assuming every action is logged.

For AI systems, maintain model/provider inventory, approved data categories, retention/processing terms, evaluation history, human approval boundaries and agent tool permissions. Limit autonomous execution steps, budgets and side effects; provide a kill switch or manual fallback. Test prompt injection, data leakage, cross-tenant access and unauthorised tool calls. Escalate harmful or unintended outputs through the incident process. Apply organisational legal and privacy requirements, including cross-border processing assessment where relevant.

## 12. FinOps and capacity

Allocate usage by service, initiative, environment and tenant where technically possible. Use Cloudflare usage analytics and AI Gateway telemetry, plus external provider invoices; reconcile to actual billing. Do not assume dashboard estimates include all costs or that all budget alerts enforce hard caps.

| Metric | Approach |
|---|---|
| Run cost | Cloudflare + external models + compute/storage/integration + attributable support |
| Unit cost | Attributable run cost / successful business tasks |
| AI consumption | Tokens or provider units, requests, retries, cache and model mix |
| Budget variance | Actual minus approved budget; forecast separately |
| Capacity headroom | Observed demand vs service quotas, concurrency and dependency limits |
| Waste | Idle resources, unused environments, failed/repeated work and unnecessary retention |

Set per-service budgets and application-level quotas where required. Alert at agreed thresholds (illustrative: 70%, 90%, 100%). Define escalation and safe throttling; avoid automatically disabling critical business services without an approved continuity plan. Review pricing, model selection, caching, batching and retention before increasing capacity. Manager approves material spending changes.

## 13. Platform as an internal product

Maintain a single platform backlog linked to the six planes. Intake comes from FDE delivery friction, incident reviews, security gaps, service changes and reuse demand. Prioritise by business impact, risk, repeat demand and reduction in delivery effort. Protect platform capacity as defined in the Manager Playbook.

Golden path lifecycle: propose → design → implement → test → publish → observe adoption → improve/deprecate. Each path has an owner, version, supported configurations, provisioning tests, security defaults, documentation and upgrade instructions. Use Backstage templates and TechDocs, GitHub CI and Cloudflare IaC. Avoid breaking existing consumers without a migration plan.

### Platform improvement record

```markdown
Plane / owner:
Problem and affected FDEs:
Existing golden path / service:
Proposed improvement:
Expected reuse or reliability benefit:
Acceptance tests:
Migration and support impact:
Priority / capacity / decision:
Adoption and outcome evidence:
```

## 14. Operations cadence and scorecard

| Frequency | Activity |
|---|---|
| Daily | Review actionable alerts, incidents, failed jobs and critical cost anomalies during support coverage |
| Weekly | Reliability and delivery blockers, upcoming changes, capacity and operational backlog |
| Fortnightly | Golden path maintenance, dependency updates and engineering assurance |
| Monthly | SLOs, incidents, spend, security exceptions, adoption and unit economics |
| Quarterly | Recovery exercises as risk requires, access review, platform roadmap and service lifecycle decisions |

| Dimension | Measures |
|---|---|
| Reliability | SLO attainment, error budget, incident count/severity, recovery time |
| Delivery | Deployment frequency, change lead time, failed deployment recovery time, change failure rate, deployment rework rate |
| Security | Open critical findings, overdue exceptions, access review and recovery evidence |
| FinOps | Budget variance, unit cost, attributable spend and quota headroom |
| Platform adoption | Golden path usage, reuse rate, provisioning lead time, FDE satisfaction |

Use trends and service context rather than individual rankings. Business benefits are reported in the Manager and Delivery playbooks.

## 15. Service retirement

Confirm sponsor decision, replacement/fallback, consumer dependencies and retention obligations. Disable new work, drain queues, reconcile transactions, export or delete data as authorised, revoke secrets and access, remove DNS/routes/resources via controlled changes, stop billing, and mark catalogue entry retired. Preserve required audit evidence. Verify no orphaned resources or integrations remain.

## 16. Systems of record and initial rollout

| Record | Proposed system |
|---|---|
| Services, owners, dependencies and runbooks | Backstage / TechDocs |
| Code, IaC, releases, changes and engineering remediation | GitHub |
| Operational telemetry | Cloudflare observability plus approved external tools |
| Platform investment, risks, capacity and portfolio decisions | OpenProject |
| Costs and service outcome reports | Cloudflare/provider billing plus reconciled management register |

Initial rollout: register production services and owners; agree tiers and support coverage; establish alerts, runbooks and cost visibility; verify recovery procedures; then automate recurring checks and golden path improvements. This playbook proposes practices, not evidence of existing controls or contractual SLOs. Confirm staffing, service limits, data requirements and escalation authority before adoption.

## Reference documentation

- https://developers.cloudflare.com/
- https://developers.cloudflare.com/workers/observability/
- https://developers.cloudflare.com/d1/
- https://developers.cloudflare.com/r2/
- https://developers.cloudflare.com/ai-gateway/
- https://developers.cloudflare.com/cloudflare-one/
- https://developers.cloudflare.com/reference-architecture/
