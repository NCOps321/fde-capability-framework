# Six platform engineering planes

Developer experience sits above the planes: catalogue, documentation, self-service and golden paths. Security and Management apply across all workloads.

| Plane | Responsibility | Minimum capability contract | Cloudflare First | Azure | AWS | Open source |
|---|---|---|---|---|---|---|
| Control | Provision, configure and deploy | Versioned provisioning, environment isolation, repeatable release | Wrangler, Cloudflare API, Terraform | Bicep | CloudFormation | Terraform / Argo CD |
| Runtime | Execute applications, AI and workflows | Bounded execution, retries, timeouts, workload identity | Workers, Containers, Workflows, AI Gateway | Functions / Container Apps | Lambda / ECS | Kubernetes |
| Data | Store, process and retrieve | Access control, retention, restore, data quality | D1, R2, KV, Vectorize | Azure SQL / Blob | Aurora / S3 | PostgreSQL / object store |
| Integration | Connect systems and providers | Authenticated interfaces, idempotency, error handling | Tunnel, Hyperdrive, MCP, Queues | API Management / Service Bus | API Gateway / SQS | Kong / Kafka |
| Security | Cross-cutting identity and protection | Least privilege, secret rotation, policy enforcement | Access, WAF, Secrets Store | Entra ID / Key Vault | IAM / Secrets Manager | Keycloak / OPA |
| Management | Cross-cutting reliability, governance and cost | Telemetry, SLOs, audit, cost allocation | Logs, Tracing, Analytics | Azure Monitor | CloudWatch | OpenTelemetry / Grafana |

Mappings are illustrative, not verified feature parity. Validate workload, regulatory, commercial and support constraints before selection.
