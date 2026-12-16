# FDE Capability Framework

**Establish, operate and continuously improve the delivery of AI-enabled business capabilities.**

An independent synthesis of platform engineering, CNCF guidance, modern operating models, Team Topologies, Lean, Agile, DevOps, SRE, DevSecOps and FinOps. It is not an official CNCF or Cloudflare framework.

Cloudflare First is the primary worked reference implementation, **not a requirement**. Any organisation can map its preferred tooling to the six platform planes, including Azure, AWS, GCP, hybrid or open-source stacks. The business operating model and acceptance criteria remain independent of provider choice.

## Start here

1. [Industry foundations](docs/foundations/index.md) — understand the underlying practices.
2. [Capability establishment](docs/playbooks/capability-establishment.md) — assess, design, mobilise and prove.
3. [Six platform planes](docs/architecture/planes.md) — choose technology based on capability contracts.
4. [Cookbook catalogue](docs/cookbooks/index.md) — select a reusable solution pattern.
5. [Cloudflare First profile](docs/implementations/cloudflare-first/index.md) or [alternative profile template](docs/implementations/implementation-template.md).
6. [Implementation toolkit](docs/toolkits/index.md) and [roadmap](docs/roadmap.md).

## Visual guides

These are illustrative **Cloudflare First reference views**, not mandatory operating structures. Example roles, allocations and tools are configurable. The visual counts refer to 42 draft paths, not certified implementations.

### 1. Operating model — big picture
![FDE operating model](docs/assets/big-picture.png)

### 2. Portfolio and capacity management
![Portfolio and capacity management](docs/assets/portfolio.png)

### 3. Delivery, technical agility and operations
![Delivery, technical agility and operations](docs/assets/delivery-technical-operations.png)

### 4. Tools and golden pathways
![Tools and golden pathways](docs/assets/tools-golden-pathways.png)

## Eight playbooks

- [Strategy & Investment](docs/playbooks/strategy-investment.md)
- [Capability Establishment](docs/playbooks/capability-establishment.md)
- [People & Organisation](docs/playbooks/people-organisation.md)
- [Manager](docs/playbooks/FDE-Manager-Playbook.md)
- [Delivery](docs/playbooks/FDE-Delivery-Playbook.md)
- [Engineering](docs/playbooks/FDE-Playbook-v1.1.md)
- [Governance & Assurance](docs/playbooks/governance-assurance.md)
- [Platform Operations](docs/playbooks/FDE-Platform-Operations-Playbook.md)

## Knowledge hierarchy

Playbooks define operating practices; cookbooks describe reusable solution patterns; golden paths are supported implementation journeys; recipes describe bounded engineering tasks. All paths in this starter are draft. The four retained V1 playbooks still contain Cloudflare-specific examples; the V2 architecture and foundations define substitution boundaries.

## Run locally

```sh
python scripts/validate.py
python -m pip install mkdocs
mkdocs serve
```

Register `catalog-info.yaml` with an existing Backstage installation for TechDocs. No infrastructure is provisioned by these commands.

## Publish

Create an empty private GitHub repository named `fde-capability-framework`, then run:

```sh
git init -b main
git add .
git commit -m "Establish FDE capability framework v2"
git remote add origin <YOUR_REPOSITORY_URL>
git push -u origin main
```

See [agent instructions](AGENTS.md) and [contributing](CONTRIBUTING.md). Keep secrets and customer data out. This release validates documentation structure, not cloud services or business readiness.

## Optional current-state assessment

[CE-01 — Rapid FDE maturity assessment](docs/toolkits/ce-01.md) — optional Backstage capability enablement golden path, independent of the 42 technical paths.
