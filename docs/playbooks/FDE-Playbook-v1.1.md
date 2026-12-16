# Forward Deployed Engineering Playbook

> V2 adoption note: this retained V1 playbook uses Cloudflare First examples. The capability framework is vendor-neutral; substitute tooling through the [six-plane model](../architecture/planes.md). Local authority and evidence take precedence.
## Cloudflare-first, enterprise-connected platform

**Version:** 1.1 | **Date:** 16 December 2026 | **Status:** Proposed reference architecture

## 1. Purpose and strategy

Engineer a platform that continuously delivers AI-enabled business capabilities. The FDE works with business teams to discover problems, test value hypotheses, integrate existing systems, deliver production solutions and measure outcomes. Prefer Cloudflare as the primary platform, not as an exclusive dependency. Extend it when workload requirements, customer constraints or economics justify another service.

The engineering control plane consists of Backstage (catalogue, TechDocs, golden paths), GitHub (source, pull requests, CI/CD), Codex/Copilot (AI-assisted engineering), Wrangler and Terraform (provisioning). Cloudflare provides the runtime and managed services.

## 2. Target architecture

```mermaid
flowchart TD
 B[Business outcomes and use cases] --> F[FDE engineering platform: Backstage, GitHub, Codex, CI/CD]
 F --> G[AI and shared golden paths]
 G --> C[Cloudflare primary platform: six engineering planes]
 C <--> I[Integration plane: external connectivity]
 I <--> E[Enterprise systems and identity]
 I <--> D[External databases and warehouses]
 I <--> A[External models and specialist AI]
 I <--> X[Customer cloud and specialist compute]
 I <--> O[External evaluation and observability]
 C --> M[Measure adoption, quality, cost and business value]
 M --> B
```

## 3. Consolidated platform engineering planes

The six-plane taxonomy is a proposed reference architecture using familiar platform engineering terms, not an official Cloudflare or industry standard. AI, agentic, knowledge and orchestration services are capabilities within these planes. Planes describe logical responsibilities, not necessarily physical deployment boundaries.

| Plane | Responsibility | Cloudflare services / tooling |
|---|---|---|
| 01 Control Plane | Provisioning, configuration, developer self-service and software delivery | Cloudflare API, Wrangler, Terraform provider, Workers Builds, preview deployments, D1, KV, Artifacts where available |
| 02 Runtime Plane | Application delivery, compute, AI inference, agents and orchestration | Workers, Workers Static Assets, Pages, Images, Stream, Durable Objects, Containers, Dynamic Workers, Workers for Platforms, Workers AI, AI Gateway, Agents SDK, Sandboxes, Browser Run, Realtime, Workflows, Queues, Cron Triggers |
| 03 Data Plane | Data persistence, ingestion, retrieval and knowledge management | D1, R2, KV, Vectorize, AI Search, Pipelines, R2 Data Catalog |
| 04 Integration Plane | Enterprise connectivity, interoperability and external services | Workers VPC, Tunnel, Hyperdrive, Service Bindings, MCP integration, REST/webhooks, Email Routing, Email Sending, DNS, CDN, Load Balancing, Smart Placement, Argo Smart Routing, global network |
| 05 Security Plane | Identity, access, security policies and workload protection | Access, Gateway, WARP, WAF, API Shield, Turnstile, Secrets Store, DLP, CASB, DDoS protection, API Tokens, account roles |
| 06 Management Plane | Observability, reliability, governance, audit and FinOps | Workers Logs, tracing, Tail Workers, Logpush, Analytics Engine, Log Explorer, Audit Logs, usage analytics, AI Gateway |

### Mapping from the original 14 planes

| Original plane | Consolidated plane |
|---|---|
| Control; Development | Control |
| Experience; Execution; Orchestration; AI inference; Agentic | Runtime |
| Knowledge; Data | Data |
| Integration; Connectivity | Integration |
| Identity and security | Security |
| Observability; Governance and FinOps | Management (identity-related governance also belongs to Security) |

Backstage is the developer-facing portal for the Control Plane; GitHub provides source control and delivery automation. Security and Management are cross-cutting concerns. The Integration Plane is part of the core architecture, not a seventh plane. It provides the extension boundary for enterprise infrastructure and specialist services. Services may appear in multiple planes when responsibilities overlap.

## 4. AI use-case golden paths

| ID | Golden path | Business application | Cloudflare-first implementation |
|---|---|---|---|
| AI-01 | Assistant / copilot | Drafting, summarisation, employee support | Workers, AI Gateway, Workers AI, D1 |
| AI-02 | Knowledge retrieval (RAG) | Policies, procedures, organisational knowledge | AI Search, R2, Vectorize, AI Gateway |
| AI-03 | Intelligent document processing | Invoices, purchase orders, engineering drawings | Workers AI, AI Gateway, R2, Workflows, Queues |
| AI-04 | Structured data extraction | Convert unstructured inputs into validated records | Workers, AI Gateway, D1, R2 |
| AI-05 | Classification and routing | Email triage, service requests | Workers AI, Queues, Workflows, AI Gateway |
| AI-06 | Content generation | Reports, correspondence, proposals | Workers, AI Gateway, R2 |
| AI-07 | Conversational analytics | Natural-language enterprise data queries | Workers, AI Gateway, Hyperdrive, D1, Sandboxes |
| AI-08 | Predictive analytics | Forecasting, maintenance, inventory | Containers, R2, Pipelines, Workflows; external ML as required |
| AI-09 | Intelligent process automation | Accounts payable, onboarding, procurement | Workflows, Queues, Workers, AI Gateway |
| AI-10 | Human-in-the-loop AI | Approvals, exception handling | Workflows, Durable Objects, D1, Access |
| AI-11 | Tool-calling agent | ERP, CRM and business system actions | Agents SDK, MCP, AI Gateway, Workers, Tunnel |
| AI-12 | Autonomous agent | Multi-step research and bounded task execution | Agents SDK, Durable Objects, Sandboxes, Workflows |
| AI-13 | Multi-agent system | Specialist agents cooperating | Agents SDK, Durable Objects, Queues, Workflows |
| AI-14 | Browser automation | Legacy web application interaction | Browser Run, Sandboxes, Agents SDK |
| AI-15 | Multimodal AI | Visual inspection, drawing interpretation | Workers AI, AI Gateway, R2, Containers |
| AI-16 | Voice and conversational AI | Transcription, voice assistants | Workers AI, Realtime, Durable Objects, AI Gateway |
| AI-17 | Continuous monitoring | Operational alerts, compliance exceptions | Cron Triggers, Agents SDK, Queues, Workflows |
| AI-18 | Enterprise AI workspace | Persistent workspaces, reusable skills and tools | Agents SDK, Durable Objects, R2, Sandboxes, MCP |
| AI-19 | AI application factory | Generate and deploy business applications | Dynamic Workers, Workers for Platforms, Sandboxes, Artifacts where available |
| AI-20 | Multi-tenant AI service | Configurable commercial AI services | Workers for Platforms, AI Gateway, D1, R2, Analytics Engine |

## 5. Shared platform golden paths

| ID | Golden path | Implementation |
|---|---|---|
| PL-01 | Model access and routing | AI Gateway, Workers AI |
| PL-02 | Prompt and context management | R2, KV, D1; versioned prompts |
| PL-03 | AI evaluation and regression | Workers, D1, Workflows; custom or external evaluation |
| PL-04 | Enterprise integration | MCP, Tunnel, Workers VPC, Hyperdrive |
| PL-05 | Data ingestion and preparation | Pipelines, R2, Queues, Workflows |
| PL-06 | Identity and access | Access, Gateway, API Shield |
| PL-07 | Secure execution and isolation | Sandboxes, Dynamic Workers, Secrets Store |
| PL-08 | AI security and guardrails | AI Gateway, DLP, WAF, Gateway; application-level validation |
| PL-09 | Observability and audit | Workers Logs, tracing, Logpush, Analytics Engine |
| PL-10 | Consumption and cost management | AI Gateway, Analytics Engine, D1 |
| PL-11 | Continuous deployment | Workers Builds, GitHub Actions, Wrangler, Cloudflare API |
| PL-12 | Business outcome measurement | Analytics Engine, D1, Pipelines; custom business metrics |

## 6. Enabling integration golden paths

| ID | Golden path | Enabling services | External targets |
|---|---|---|---|
| INT-01 | External model integration | AI Gateway | OpenAI, Anthropic, Gemini, Azure OpenAI |
| INT-02 | Private enterprise connectivity | Workers VPC, Tunnel | Customer networks, private APIs |
| INT-03 | Enterprise database integration | Hyperdrive or database-specific connectors | PostgreSQL, MySQL; SQL Server via suitable external connector/API |
| INT-04 | Business system integration | Workers, REST, webhooks, Queues | ERP, CRM, HRIS, Microsoft 365 |
| INT-05 | External agents and tools | MCP, Agents SDK | LangGraph, LangChain, specialist tools |
| INT-06 | Specialist Python execution | Containers, Sandboxes | Python libraries, data science workloads |
| INT-07 | External cloud execution | Workers, authenticated APIs | AWS, Azure, GCP, Kubernetes, GPU services |
| INT-08 | Identity federation | Access, SAML/OIDC | Entra ID, Okta; Clerk for application identity where appropriate |
| INT-09 | External telemetry and evaluation | OpenTelemetry, export adapters | Grafana, Datadog, LangSmith, Braintrust, Langfuse, HoneyHive |
| INT-10 | Enterprise data platform integration | R2, Pipelines, API connectors | Snowflake, Databricks, Fabric |

Use standard API contracts, OAuth/OIDC, least-privilege service credentials, retries with backoff, idempotency keys, timeouts, dead-letter handling and reconciliation. MCP is a tool interface, not a substitute for authorisation. Validate private connectivity and supported protocols before selecting a connector.

## 7. Technology choices and constraints

| Layer | Cloudflare-first | Extension / constraint |
|---|---|---|
| Languages | TypeScript, SQL | Python Workers have runtime/library limitations; use containers or external Python, Go or Java when appropriate. |
| Infrastructure | Workers, Containers, Wrangler, Terraform | No native managed Kubernetes equivalent; retain customer IaC and cloud execution options. |
| Relational data | D1 | SQLite semantics and service limits; use PostgreSQL/MySQL via Hyperdrive where needed. |
| Enterprise data | R2, Pipelines | Existing warehouses and lakehouses remain external; use connectors. |
| Vector data | Vectorize, AI Search | pgvector, Pinecone, Weaviate, Qdrant when requirements justify them. |
| Models | Workers AI, AI Gateway | External LLMs and specialist model hosting; training/GPU workloads external by default. |
| Agents | Agents SDK | LangGraph/LangChain via suitable runtime or API. |
| Workflow | Workflows, Queues | Temporal, Airflow or customer orchestration if required. |
| Observability | Workers Logs, tracing | External OpenTelemetry-compatible backends as needed. |
| Evaluation | Custom evaluation harness | LangSmith, Braintrust, HoneyHive, Langfuse for advanced experimentation. |
| Identity | Access | Customer identity federation; separate end-user application identity where required. |

Workers are resource-bounded edge runtimes, not persistent general-purpose servers. Check CPU, memory, execution, storage, throughput, container and regional constraints against current documentation. Cloudflare-specific APIs (D1, Durable Objects, Workflows and bindings) create switching costs. Customer security, data residency, regulatory requirements and mandated cloud environments can require external or customer-hosted execution.

## 8. Foundational application golden paths

- Web application: Workers, Static Assets, D1, DNS.
- Business API: Workers, D1, Service Bindings.
- Business process automation: Workers, Workflows, Queues.
- AI-enabled application: Workers, AI Gateway, R2.
- Knowledge assistant: AI Search, Vectorize, R2.
- Autonomous agent: Agents SDK, Durable Objects, Sandboxes.
- Enterprise integration: Workers, Tunnel, Hyperdrive, Queues.
- Multi-tenant SaaS: Workers for Platforms, tenant-isolated storage, metering.
- Security audit: Cloudflare Security Audit Skill, GitHub Actions, human review.
- Production readiness: automated tests, access controls, observability, rollback.

## 9. FDE delivery lifecycle

1. Discover the business problem, process owner, baseline and measurable outcome.
2. Select the simplest golden path; determine data access, risk, integration and customer constraints.
3. Test a value hypothesis with representative data and an explicit acceptance threshold.
4. Provision through a Backstage template and version-controlled infrastructure.
5. Engineer incrementally with AI-assisted development, review and automated tests.
6. Validate model quality, security, operational behaviour and business acceptance.
7. Release through CI/CD with a rollback or recovery plan and named operational ownership.
8. Measure adoption, quality, unit cost and business outcome; improve or retire the capability.
9. Feed reusable improvements back into the golden path and catalogue.

## 10. Golden path implementation contract

Every golden path should include:

- Business applicability, exclusions and architecture decision records.
- Backstage template, catalogue entity, owner, TechDocs and dependency inventory.
- Repository scaffold, infrastructure definitions, environment configuration and CI/CD.
- Data classification, tenant isolation, identity, least privilege and secret handling.
- Threat model, security audit, dependency scanning and remediation evidence.
- Unit, integration, end-to-end, AI evaluation and business acceptance tests as applicable.
- Model/prompt versioning, structured-output validation, representative evaluation datasets, quality thresholds and regression gates.
- Human approval for high-impact actions, tool allowlists, prompt-injection defences, execution budgets and kill switches where applicable.
- Logs, traces, redaction, alerts, cost metering, retention and incident runbook.
- Deployment, migration, backup/recovery and rollback procedures; production sign-off.

## 11. Architecture decision rules

- **Cloudflare first:** native services when functional, commercial and risk requirements are met.
- **Cloudflare extended:** containers and specialist libraries when Workers are insufficient.
- **Cloudflare connected:** integrate enterprise systems rather than unnecessarily replace them.
- **Cloudflare independent:** use portable interfaces and customer-hosted execution when required.
- Prefer deterministic automation over AI when rules suffice. Start with bounded workflows and human approvals before granting agent autonomy.
- Keep external dependencies optional; do not create a multi-cloud operating burden without a demonstrated need.
- Meter model and infrastructure consumption per capability and tenant; apply quotas and budgets. Commercial markup is a separate pricing decision, not a platform assumption.

## 12. Maturity and implementation priorities

| Level | Capability | Indicative position |
|---|---|---|
| 1 | Cloud-native application delivery | Established in existing projects |
| 2 | Continuous software delivery | Established patterns |
| 3 | Internal developer platform | Developing: Backstage, catalogue, templates, security golden paths |
| 4 | Shared AI capability platform | Emerging: model routing, evaluation, orchestration, metering |
| 5 | Continuous business capability delivery | Target: repeatable, measurable business outcomes |

Prioritise reusable provisioning, security assurance, shared AI access/evaluation, enterprise connectors and business outcome measurement. Build golden paths in response to real use cases rather than implementing the entire catalogue upfront.

Existing applications (MyTypology, CrewData, Miami Swimming Club, Steel Fabrication and CostPlus Automation) can serve as validation environments. CostPlus Automation is a candidate for testing multitenancy and consumption-based pricing. These maturity observations are indicative, not an infrastructure audit.

## 13. References and verification

- [FDE Academy: Forward Deployed Engineer Tech Stack](https://fde.academy/blog/forward-deployed-engineer-tech-stack) — core stack framing supplied by the user.
- [Cloudflare Developer Documentation](https://developers.cloudflare.com/)
- [Cloudflare Reference Architectures](https://developers.cloudflare.com/reference-architecture/)
- [Workers limits](https://developers.cloudflare.com/workers/platform/limits/)
- [Python Workers](https://developers.cloudflare.com/workers/languages/python/)
- [Containers](https://developers.cloudflare.com/containers/)
- [Hyperdrive](https://developers.cloudflare.com/hyperdrive/)
- [Workers VPC](https://developers.cloudflare.com/workers-vpc/)
- [Cloudflare One](https://developers.cloudflare.com/cloudflare-one/)
- [Agents SDK](https://developers.cloudflare.com/agents/)
- [AI Gateway](https://developers.cloudflare.com/ai-gateway/)
- [AI Search](https://developers.cloudflare.com/ai-search/)
- [Cloudflare Security Audit Skill](https://github.com/cloudflare/security-audit-skill)

**Verification note:** This playbook consolidates the conversation into a proposed engineering taxonomy, not an official Cloudflare or FDE Academy standard. Product names, availability, preview status, quotas, pricing and compatibility have not been independently revalidated for this edition. Confirm them against current vendor documentation before implementing each golden path. Several patterns require custom adapters, application-level controls or external services; the listed services do not automatically deliver the complete capability.
