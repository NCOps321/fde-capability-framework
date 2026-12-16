# FDE Capability Framework

**Establish, operate and continuously improve the delivery of AI-enabled business capabilities.**

An independent synthesis of platform engineering, CNCF guidance, modern operating models, Team Topologies, Lean, Agile, DevOps, SRE, DevSecOps and FinOps. It is not an official CNCF or Cloudflare framework.

Cloudflare First is the primary worked reference implementation, **not a requirement**. Any organisation can map its preferred tooling to the six platform planes, including Azure, AWS, GCP, hybrid or open-source stacks. The business operating model and acceptance criteria remain independent of provider choice.

## [Follow the Banksia Freight story](https://ncops321.github.io/fde-capability-framework/)

See how a freight team turns a pilot at the docks into a repeatable engineering practice. Select **Explore framework** on any of the nine scenes to find the relevant playbooks and implementation guides. Pin the panel to follow the links as you scroll.

[Try the maturity assessment](https://ncops321.github.io/fde-capability-framework/assessment/) · [Download v2.1](https://github.com/NCOps321/fde-capability-framework/releases/tag/v2.1)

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

## Website

Preview the story with `python -m http.server 8766 --bind 127.0.0.1 --directory website`. The assessment link opens the hosted tool. To preview the assessment separately, serve `tools/maturity-assessment` on another port.

GitHub Actions validates pull requests and pushes. Successful builds on `main` publish the story and assessment to GitHub Pages.

See [agent instructions](AGENTS.md) and [contributing](CONTRIBUTING.md). Keep secrets and customer data out. This release validates documentation structure, not cloud services or business readiness.

## Licensing

Framework content is available under CC BY 4.0 and code under MIT. See [licence terms](LICENSE).

## Optional current-state assessment

[CE-01 — Rapid FDE maturity assessment](docs/toolkits/ce-01.md) — optional Backstage capability enablement golden path, independent of the 42 technical paths.
