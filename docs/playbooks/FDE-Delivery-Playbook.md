# FDE Delivery Playbook

> V2 adoption note: this retained V1 playbook uses Cloudflare First examples. The capability framework is vendor-neutral; substitute tooling through the [six-plane model](../architecture/planes.md). Local authority and evidence take precedence.

**Version:** 1.0 | **Date:** 16 December 2026 | **Status:** Proposed operating standard

**Owner:** Lead FDE (maintained by the FDE Manager)  
**Companions:** [Manager](FDE-Manager-Playbook.md) · [Engineering](FDE-Playbook-v1.1.md) · [Platform Operations](FDE-Platform-Operations-Playbook.md)

## 1. Purpose and principles

Deliver measurable business capabilities through short evidence-driven iterations, using the Cloudflare-first engineering platform and its AI, shared platform and integration golden paths. The FDE is embedded in the business process, not merely implementing a specification.

- Start with a business problem, baseline and accountable sponsor, not a model or technology.
- Observe the real workflow and test the smallest useful intervention.
- Prefer existing golden paths; extend the platform when a reusable gap is demonstrated.
- Treat AI output as untrusted until validated; retain deterministic controls for consequential actions.
- Deliver in small increments with automated tests, business validation and rollback.
- Own technical delivery through operational handover and support the sponsor in measuring value.

## 2. Roles and interfaces

| Role | Responsibility |
|---|---|
| Business sponsor | Outcome, funding, prioritisation input, business acceptance and benefits |
| Business process owner | Workflow, controls, representative cases, adoption and operating procedures |
| FDE Manager | Portfolio priority, capacity, escalation and investment decisions |
| Lead FDE | End-to-end technical delivery, evidence, risks, coordination and handover |
| Supporting FDE / plane owner | Specialist implementation, reusable components and peer review |
| Security / data authority | Risk, data use and exceptions within delegated authority |
| Operational owner | Accepts support responsibility, runbook and service targets |

A small team may combine roles, but the Lead FDE must not self-approve business acceptance or exceptions outside delegated authority.

## 3. Delivery lifecycle

```mermaid
flowchart LR
 D[Discover] --> A[Assess] --> X[Experiment] --> E[Engineer] --> P[Deploy] --> R[Realise] --> S[Scale and reuse]
 X -->|Pivot| A
 X -->|Stop| T[Record learning]
 R -->|Improve| E
 S -->|Golden path improvements| E
```

These are evidence gates, not waterfall phases. Use a single initiative ID across the portfolio, GitHub, Backstage and operational telemetry. Iterate within stages; do not bypass release controls.

| Stage | FDE activities | Minimum exit evidence | Decision owner |
|---|---|---|---|
| Discover | Observe work, map process and exceptions, identify users and pain | Sponsor, problem statement, current workflow | Sponsor / manager |
| Assess | Baseline, hypothesis, feasibility, data permissions, risk and cost envelope | Experiment charter, golden path, acceptance thresholds | Manager with sponsor and relevant authorities |
| Experiment | Time-box prototype, test representative cases, compare alternatives | Results against thresholds, cost and limitations | Manager and sponsor: proceed, pivot or stop |
| Engineer | Build incrementally, automate tests, evaluate AI, document controls | Release evidence, peer review, resolved or accepted risks | Lead FDE and delegated assurance authority |
| Deploy | Validate in target environment, train, release, monitor and hand over | Business acceptance, rollback, support ownership | Sponsor and operational owner; authorised release approver |
| Realise | Compare actual adoption, quality, costs and outcomes with baseline | Outcome review, follow-up actions | Sponsor |
| Scale and reuse | Extract reusable assets, update golden paths, assess rollout | Registered asset or documented reason not to reuse | Plane owner / manager |

## 4. Discover and assess

Use a short discovery session with the process owner and frontline users. Record triggers, input data, handoffs, decisions, exceptions, systems of record, controls and outputs. Measure existing volumes, processing time, error/rework rate and cost where possible. Distinguish measured baselines from estimates.

### Opportunity / experiment charter template

```yaml
initiative_id: FDE-XXX
business_sponsor: TBD
process_owner: TBD
lead_fde: TBD
problem: TBD
users_and_workflow: TBD
baseline:
  metric: TBD
  value: TBD
  period_and_source: TBD
hypothesis: TBD
success_threshold: TBD
quality_and_safety_thresholds: TBD
golden_paths: []
planes_impacted: []
data_classification_and_permissions: TBD
systems_of_record: []
experiment_scope_and_exclusions: TBD
capacity_timebox_and_cost_cap: TBD
human_approval_boundary: TBD
operational_owner: TBD
decision_date: TBD
```

Do not start an experiment with live sensitive data until authorisation, retention and provider processing terms are established. Use synthetic or approved redacted data otherwise.

## 5. Select golden paths

Use the Engineering Playbook catalogue as the source of truth. Combine paths rather than inventing a new architecture for every project.

| Business pattern | Primary AI golden paths | Typical companion paths |
|---|---|---|
| Employee assistance | AI-01, AI-06 | AI-02, AI-10 |
| Knowledge search | AI-02 | PL-05, PL-03 |
| Documents and records | AI-03, AI-04, AI-05 | AI-10, INT-04 |
| Analytics and forecasting | AI-07, AI-08 | INT-03, INT-10 |
| Business process automation | AI-09, AI-10 | AI-04, INT-04 |
| Agents acting across systems | AI-11, AI-12, AI-13 | INT-05, PL-07 |
| Legacy web workflows | AI-14 | AI-10, PL-06 |
| Image and voice | AI-15, AI-16 | PL-03, PL-08 |
| Continuous monitoring | AI-17 | AI-05, PL-09 |
| AI workspaces and SaaS | AI-18, AI-19, AI-20 | PL-10, PL-11 |

All projects consider shared model access, evaluation, security, observability, cost and business measurement paths. Validate service availability and limits at design time. Use an architecture decision record (ADR) for justified external dependencies or deviations.

## 6. Experiment and evaluate

Time-box experiments based on uncertainty and capacity; agree the budget with the manager. Prototype the highest-risk assumption first. Compare with the existing process and a non-AI alternative where sensible.

| Evaluation dimension | Evidence |
|---|---|
| Task quality | Representative labelled cases, correctness, completeness, failure examples |
| Retrieval | Relevant sources, grounding, citation accuracy, access isolation |
| Extraction | Field-level accuracy, missing values, validation and exception rates |
| Agent execution | Correct tool selection, permission boundaries, safe failure, duplicate prevention |
| Performance | End-to-end latency, throughput and cost per successful task |
| Business usability | Observed user completion, feedback, rework and adoption intent |
| Safety | Prompt injection, sensitive data leakage, cross-tenant access, unauthorised actions |

Version the evaluation dataset, prompts, models and configuration. Separate development examples from held-out acceptance cases. Record denominators, sample limitations and known failures. Thresholds are agreed per use case, not universal. An AI judge can assist but does not replace human or deterministic checks for critical outputs.

### Experiment decision record

| Field | Required evidence |
|---|---|
| Hypothesis and baseline | Original charter and measurement source |
| Test results | Dataset version, metrics, failures, costs |
| Business validation | Named reviewer and observed outcomes |
| Recommendation | Proceed, pivot or stop; reasoning and remaining uncertainty |
| Next investment | Scope, capacity and operational implications |

## 7. Engineer production capability

Create the repository through the applicable Backstage golden path. Register owner, dependencies, environment and data classification. GitHub is the source of truth for code and engineering work. Link the portfolio initiative in the repository and pull requests.

| Plane | Delivery design and evidence |
|---|---|
| Control | IaC, CI/CD, environment separation, reproducible configuration and approvals |
| Runtime | Worker/Container selection, workflow state, timeouts, quotas, failure handling |
| Data | Schema, migrations, retention, tenant isolation, recovery and validation |
| Integration | API contracts, authentication, retries, idempotency, reconciliation and ownership |
| Security | Threat model, least privilege, secrets, access tests and data protection |
| Management | Logs, traces, alerts, service targets, usage budgets and outcome instrumentation |

Prefer deterministic orchestration for predictable processes. Use agentic execution when reasoning or tool selection is genuinely required. Apply scoped tool permissions, action allowlists, step and cost limits, and explicit approval before consequential writes. Keep the authoritative enterprise system of record intact unless formally approved.

### Definition of ready

- Sponsor, process owner, Lead FDE, outcome and scope identified.
- Acceptance criteria and representative data agreed.
- Dependencies, risks, golden paths and required plane support identified.
- Capacity allocated and data access authorised.

### Definition of done (production increment)

- Code reviewed and automated checks passed; evaluation regression thresholds met.
- Security, integration, data and migration controls tested as applicable.
- Business acceptance demonstrated against agreed scenarios.
- Deployment and rollback procedures verified; data changes have a recovery strategy.
- Service catalogue, runbook, monitoring, costs and ownership updated.
- Remaining defects and accepted exceptions recorded with owners and review dates.

## 8. Deploy and validate

Use development and controlled production environments; add staging where justified. Keep test credentials and datasets separate. Prefer pull requests and automated releases, with approvals proportionate to risk. Verify deployed revision, bindings, permissions, connectivity, data migrations, smoke tests and alert delivery. Use incremental rollout or feature flags where practical. Roll back or disable affected functionality if acceptance or safety thresholds fail. Reconcile partially completed transactions before retrying.

### Business validation record

| Scenario | Expected outcome | Actual outcome | Pass/fail | Evidence / reviewer |
|---|---|---|---|---|
| Normal workflow | TBD | TBD | TBD | TBD |
| Exception / missing data | TBD | TBD | TBD | TBD |
| Unauthorised action | Blocked | TBD | TBD | TBD |
| Dependency failure / retry | Safe recovery, no duplicate write | TBD | TBD | TBD |
| Business outcome sample | Agreed target | TBD | TBD | TBD |

Business validation is not just a successful deployment. Obtain named acceptance, communicate workflow changes, provide training and confirm operational ownership. Link to the Platform Operations Playbook for runbooks, support and incidents.

## 9. Realise value

Agree measurement windows and baseline before deployment. Track actual completed tasks, quality, adoption and consumption rather than model calls alone.

| Measure | Calculation / approach |
|---|---|
| Adoption | Active eligible users / eligible users; define activity period |
| Time saved | (Baseline minutes - observed minutes) × completed comparable tasks |
| Quality | Errors, rework or accepted outputs / evaluated tasks |
| Unit economics | Attributable operating cost / successfully completed tasks |
| Net benefit | Validated attributable financial benefits less incremental costs; avoid double counting |

Separate capacity released from cash savings. Record one-off build cost separately from ongoing operating cost. Compare like-for-like workflows and identify confounding changes. Sponsor confirms benefits; manager uses results for portfolio decisions.

## 10. Scale and reuse

After validation, identify stable interfaces, reusable templates, connectors, test fixtures and evaluation patterns. Plane owner reviews suitability for shared use, tenancy, documentation, support and versioning. Register accepted assets in Backstage and publish golden path changes via GitHub. Do not generalise a one-off solution without evidence of reuse demand.

## 11. Working cadence and reporting

Daily: resolve blockers and verify delivery flow. Weekly: demonstrate working capability to business users; update portfolio status, evidence, capacity and decisions. Fortnightly: review engineering quality and reuse opportunities. After release: review outcomes at sponsor-agreed checkpoints.

### Weekly initiative update template

```markdown
Initiative / stage / Lead FDE:
Outcome and target:
Working capability demonstrated:
Evidence and latest measures:
Next increment:
Risks, dependencies and decisions required:
Capacity / forecast cost:
Release and operational readiness:
Reusable assets / plane support required:
```

## 12. Example: accounts payable automation

Illustrative only: observe invoice intake and matching; baseline manual effort and exception rates. Select AI-03, AI-04, AI-09 and AI-10 with INT-04. Use R2 for authorised documents, Workers and AI Gateway for extraction, D1 for processing state, Workflows/Queues for orchestration and authenticated ERP integration. Validate extracted fields against purchase orders; route discrepancies to staff. Keep posting approval and the ledger in the ERP. Test duplicates, tax totals, missing orders, supplier changes and integration outages. Measure accepted invoices, rework, processing time and cost per successful invoice. No autonomous payment release is assumed.

## 13. Adoption and assumptions

This is a proposed standard for a small matrix FDE team, not a verified description of existing processes. Establish named authorities, thresholds, timeboxes and tools during onboarding. Start with one initiative, use the templates, then refine based on observed delivery friction. Cloudflare product capabilities and contractual requirements must be verified for each implementation.
