# FDE Manager Playbook

> V2 adoption note: this retained V1 playbook uses Cloudflare First examples. The capability framework is vendor-neutral; substitute tooling through the [six-plane model](../architecture/planes.md). Local authority and evidence take precedence.

**Version:** 1.0 | **Status:** Proposed operating model | **Date:** 16 December 2026

**Companion:** FDE Engineering Playbook v1.1 — Cloudflare-first, six-plane architecture.

## 1. Purpose

The Forward Deployed Engineering (FDE) Manager runs a portfolio of business capability delivery initiatives, balancing demand, engineering capacity, platform maturity, risk and realised value. The objective is to continuously deliver AI-enabled business capabilities while reducing the marginal cost and time of subsequent delivery.

The engineering playbook defines how solutions are engineered; this playbook defines how the team identifies, prioritises, delivers, scales and measures those solutions.

## 2. Operating model

Use a matrix model: assign FDEs to business opportunities end to end, while maintaining primary and secondary technical ownership across platform planes. Avoid creating six separate delivery silos.

```mermaid
flowchart TD
    A[Business strategy and demand] --> B[FDE Manager: portfolio, capacity, value and assurance]
    B --> C[Project A: Finance automation]
    B --> D[Project B: Manufacturing AI]
    B --> E[Project C: Sales enablement]
    C --> F[Shared platform and golden paths]
    D --> F
    E --> F
    F --> G[Control / Runtime / Data / Integration / Security / Management]
    G --> H[Cloudflare-first platform and external services]
```

| Role | Accountability |
|---|---|
| Business sponsor | Owns business outcome, process change, funding and acceptance |
| FDE Manager | Owns portfolio, prioritisation, capacity, delivery system and escalation |
| Lead FDE | Owns technical delivery, evidence and coordination for an initiative |
| Plane owner | Maintains shared standards, golden paths, reliability and technical roadmap |
| Supporting FDE | Provides specialist engineering and peer review |
| Business users / operational owner | Validate workflows, adoption and ongoing operation |
| Security / governance authority | Approves exceptions and risks within delegated authority |

A person may hold multiple roles in a small team. Business benefits remain accountable to the business sponsor, with the FDE responsible for enabling and evidencing them.

## 3. Management capability framework

| Capability | Responsibility |
|---|---|
| Demand management | Discover and qualify business opportunities |
| Portfolio management | Prioritise and manage the delivery pipeline |
| Capacity management | Allocate FDEs based on skills, availability and complexity |
| Delivery management | Manage flow, dependencies and impediments |
| Platform management | Develop reusable capabilities across six planes |
| Engineering assurance | Maintain architecture, security and quality standards |
| Value management | Validate business outcomes and benefits realisation |
| Financial management | Manage delivery, consumption and operating costs |
| People management | Develop engineering skills and technical ownership |
| Change management | Drive adoption and operational readiness |

## 4. Delivery pipeline

```mermaid
flowchart LR
    A[Discover] --> B[Assess] --> C[Experiment] --> D[Engineer] --> E[Deploy] --> F[Realise] --> G[Scale and reuse]
    C -->|Revise hypothesis| B
    F -->|Improve capability| D
    G -->|Reusable patterns| C
```

| Stage | Activities | Exit evidence / decision |
|---|---|---|
| Discover | Observe business process, identify problem, establish owner | Qualified opportunity with sponsor and problem statement |
| Assess | Establish baseline, value hypothesis, feasibility, data readiness, risk and golden path | Prioritised opportunity and approved experiment scope |
| Experiment | Prototype, test representative cases and validate with users | Evidence of business and technical feasibility; proceed, pivot or stop |
| Engineer | Build production capability, automate tests, evaluate AI quality, implement controls | Engineering assurance and release readiness evidence |
| Deploy | Release, train users, establish monitoring and operational ownership | Business acceptance, rollback plan and support handover |
| Realise | Measure adoption, benefits, quality and operating costs against baseline | Validated outcome or corrective action |
| Scale and reuse | Extract reusable components and improve golden paths | Reusable asset registered or reason not to reuse documented |

The stages are evidence gates, not mandatory sequential waterfall phases. Experiments may be stopped when the hypothesis fails. Production releases must not bypass security or acceptance controls.

## 5. Demand and portfolio prioritisation

Maintain one demand backlog. Record the business owner, problem, baseline, target outcome, estimated value, effort, risks, dependencies, golden path and required platform planes.

| Criterion | Suggested weight |
|---|---:|
| Business value | 25% |
| Strategic alignment | 15% |
| Technical feasibility | 15% |
| Time to value | 15% |
| Platform reusability | 15% |
| Business readiness | 10% |
| Risk manageability | 5% |
| **Total** | **100%** |

Score each criterion from 1 (unfavourable) to 5 (favourable). For risk manageability, 5 means risks are readily manageable. Weighted score = sum(weight × score / 5). Suggested bands: 80–100 high, 60–79 medium, below 60 low. Use the score as decision support, not automatic approval. Unresolved mandatory security, legal or data-access constraints override the ranking. Record prioritisation decisions and assumptions.

### Portfolio register template

| ID | Opportunity | Sponsor | Lead FDE | Stage | Score | Golden path | Planes | Next decision | Target outcome | Status |
|---|---|---|---|---|---:|---|---|---|---|---|
| FDE-001 | Example: AP automation | TBD | TBD | Discover | — | AI-03 / AI-09 | Runtime, Data, Integration | Qualify | TBD | Proposed |

Set explicit work-in-progress limits based on available capacity and specialist constraints. Do not start new initiatives merely because they are approved; pull them into delivery when capacity and prerequisites are available.

## 6. Platform plane ownership

| Plane | Shared engineering responsibility |
|---|---|
| Control | Provisioning, CI/CD, infrastructure configuration and self-service |
| Runtime | Application execution, AI inference, agents and orchestration |
| Data | Storage, processing, knowledge retrieval and data quality |
| Integration | Enterprise connectivity, APIs, interoperability and external services |
| Security | Identity, access, isolation, application and network protection |
| Management | Observability, governance, reliability, audit and FinOps |

### Example five-person capability matrix

P = primary owner; S = secondary capability; — = no designated ownership.

| Plane | FDE 1 | FDE 2 | FDE 3 | FDE 4 | FDE 5 |
|---|---|---|---|---|---|
| Control | P | S | — | — | S |
| Runtime | S | P | S | — | S |
| Data | — | S | P | S | — |
| Integration | S | — | S | P | S |
| Security | S | — | — | S | P |
| Management | P | — | S | — | S |

Plane owners maintain standards, reusable templates, documentation, operational health and a platform improvement backlog. Primary ownership is not exclusive delivery responsibility. Maintain secondary coverage and cross-training to avoid single-person dependencies.

## 7. Capacity management

| Work category | Starting allocation |
|---|---:|
| Business capability delivery | 60% |
| Shared platform engineering | 20% |
| Discovery and experimentation | 10% |
| Support and technical debt | 10% |

Apply these percentages to net available engineering capacity after leave and other commitments. For five full-time FDEs with 25 available person-days per week, the indicative allocation is 15 / 5 / 2.5 / 2.5 person-days respectively. Rebalance weekly based on operational demand, dependencies and business priorities. Protect platform improvement capacity and track unplanned support work.

## 8. Management cadence

| Frequency | Activity | Output |
|---|---|---|
| Daily | Delivery flow, blockers and operational incidents | Blocker ownership and immediate actions |
| Weekly | Portfolio review, capacity allocation, business demonstrations | Updated priorities, assignments and decisions |
| Fortnightly | Engineering review, golden path improvements and planning | Assurance actions and platform backlog |
| Monthly | Business outcomes, platform costs, risks and benefits | Outcome dashboard and corrective actions |
| Quarterly | Investment priorities, platform roadmap and skills | Portfolio direction and capability development plan |

### Weekly portfolio review agenda

1. Review business outcomes and demonstrations.
2. Review active work, ageing items and blocked dependencies.
3. Decide which opportunities to start, continue, pivot, pause or stop.
4. Resolve capacity conflicts and assign accountable owners.
5. Review security, operational risks and cost exceptions.
6. Confirm next decisions and update the portfolio register.

## 9. Performance dashboard

| Dimension | Measures |
|---|---|
| Business value | Benefits realised, adoption, hours saved, revenue enabled, cost reduction, quality improvement |
| Delivery performance | Lead time, throughput, time to first value, work in progress, blocked time |
| Engineering performance | Deployment frequency, change lead time, failed deployment recovery time, change failure rate, deployment rework rate |
| Platform performance | Golden path adoption, component reuse, cost per capability, reliability and security compliance |

Define each measure, baseline, target, data source and reporting owner. Distinguish forecast from realised benefits and avoid double-counting. Use team-level trends rather than individual ticket counts, story points or lines of code as performance proxies.

### Outcome register template

| Initiative | Metric | Baseline | Target | Actual | Measurement period | Business owner | Evidence |
|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

## 10. Engineering assurance and platform governance

Use the companion FDE Engineering Playbook for the six planes, AI use-case golden paths, shared platform golden paths and enabling integration golden paths.

- **Cloudflare first:** prefer native services when requirements are met.
- **Cloudflare extended:** use containers and specialist libraries where required.
- **Cloudflare connected:** integrate customer systems and external services.
- **Cloudflare independent:** preserve portable interfaces where requirements dictate alternative execution.

For each production initiative, require a named owner, architecture decision record where needed, data classification, access controls, threat assessment, automated tests, AI evaluation evidence where applicable, business acceptance, monitoring, cost limits, support and rollback arrangements. Use human approval for consequential AI actions where required by risk. Track exceptions with an approver, rationale, compensating controls and review date.

## 11. Management toolset

| Capability | Proposed tool |
|---|---|
| Strategic portfolio, demand, milestones, dependencies and risks | OpenProject |
| Engineering backlog and implementation evidence | GitHub Issues / Projects |
| Internal developer portal and service catalogue | Backstage |
| Engineering documentation | Backstage TechDocs |
| Source control and CI/CD | GitHub |
| AI-assisted engineering | Codex / Copilot |
| Cloud infrastructure | Cloudflare |
| Operational monitoring | Cloudflare Observability |
| Financial and AI usage management | Cloudflare Analytics / AI Gateway, external billing where relevant |
| Business benefits | Outcome register and dashboards |

OpenProject is the portfolio source of truth; GitHub is the engineering source of truth; Backstage is the service and platform documentation source of truth. Link records using a common initiative ID rather than duplicating status manually. External tool costs and customer infrastructure usage must be included in financial reporting.

## 12. Playbook library

| Playbook | Owner | Purpose |
|---|---|---|
| FDE Manager Playbook | FDE Manager | Portfolio, team, investment and business value |
| FDE Delivery Playbook | FDE team | Discovery through realised outcomes |
| FDE Engineering Playbook | Engineering team | Architecture, golden paths, standards and assurance |
| FDE Platform Operations Playbook | Plane owners | Operate, maintain and improve the shared platform |

```mermaid
flowchart TD
    A[Business strategy: Where to play / How to win] --> B[FDE Manager Playbook]
    B --> C[FDE Delivery Playbook]
    C --> D[FDE Engineering Playbook]
    D --> E[Cloudflare-first platform: six planes]
    E <--> F[FDE Platform Operations Playbook]
    F --> B
```

## 13. Initial implementation priorities

1. Establish a single opportunity and portfolio register with named business sponsors.
2. Assign primary and secondary plane owners and map team skills.
3. Agree capacity allocations, work-in-progress limits and decision authority.
4. Link active initiatives to GitHub repositories, Backstage components and golden paths.
5. Establish weekly portfolio reviews and monthly business outcome reporting.
6. Review actual delivery performance and adjust the operating model quarterly.

## 14. Assumptions and tailoring

This is a proposed operating model, not a statement of current team staffing or a mandated industry standard. The five-person team, percentages, scoring weights, thresholds and tools are illustrative defaults to validate against business priorities, authority, staffing and budget. No live portfolio or staffing data has been assumed. The companion engineering playbook remains the authoritative source for technical patterns.

**Management principle:** The manager is not simply delivering a pipeline of projects. The manager is increasing the organisation's capacity to continuously deliver valuable business capabilities, while reducing the marginal cost and time of delivering each subsequent capability.
