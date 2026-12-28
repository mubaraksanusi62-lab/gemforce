# GEMFORCE

**A modular toolkit of specialist AI skills, engineering workflows, and agent-orchestration patterns.**

GEMFORCE helps make AI-assisted software work more structured, directed, and repeatable. It is Gemini-first and designed with platform portability in mind.

> GEMFORCE is an independent project. It is not affiliated with, endorsed by, or an official product of Google or Gemini.

## Start here

New to GEMFORCE? Read the **[User Guide](docs/USER-GUIDE.md)** first. It explains how to load skills, choose specialists, direct Gemini, work in phases, and review deliverables— including a phone-friendly workflow.

Then explore:
- [19 specialist skills](skills/README.md)
- [Skill Activation Guide](docs/SKILL-ACTIVATION-GUIDE.md)
- [Phased Software Delivery Workflow](workflows/PHASED-SOFTWARE-DELIVERY.md)
- [Role Handoff Contract](agents/ROLE-HANDOFF-CONTRACT.md)
- [Platform Portability Guide](docs/PLATFORM-PORTABILITY.md)

## What lives here?

- **Skills** — focused instructions and reference material for specialist roles.
- **Agents** — role definitions, responsibilities, and handoff contracts.
- **Workflows** — repeatable processes for planning, designing, building, reviewing, and shipping.
- **Docs** — setup guides, architecture notes, and practical usage documentation.
- **Tests** — evaluation scenarios and benchmark material.

## Project status

The repository contains 19 authored specialist skill entry points, activation guidance, phased delivery workflows, role handoff guidance, a user guide, a structural validator, and an initial benchmark plan.

The skill files are ready to be used as instruction packages. Their formal review and runtime evaluation status is tracked separately in [Project Status](docs/PROJECT-STATUS.md). A successful structure check does not by itself prove that every skill works equally well on every model or host platform.

## Repository structure

```text
gemforce/
├── skills/          # 19 specialist AI skill packages
├── agents/          # Agent role definitions and handoff contracts
├── workflows/       # Reusable engineering workflows
├── docs/            # User, activation, portability, and project guides
├── tests/           # Evaluation cases and benchmark material
├── scripts/         # Repository validation utilities
├── .github/         # Issue templates and automated checks
├── CONTRIBUTING.md
├── LICENSE
├── SECURITY.md
└── README.md
```

## Using a skill

Each skill has a `SKILL.md` entry point. Open the file, provide its instructions to a compatible AI host, and give it a specific task, context, constraints, deliverable, and acceptance criteria.

Start with the smallest useful specialist set. A skill provides instructions and reusable knowledge; it does not automatically grant filesystem access, code execution, browser automation, external APIs, deployment, persistent memory, or independent agent spawning. Those capabilities depend on the host runtime and connected tools.

## Design principles

1. **Specialization over giant prompts** — activate only roles relevant to the current task.
2. **Clear ownership** — define each role's inputs, outputs, and boundaries.
3. **Human direction** — keep important product and creative decisions with the project owner.
4. **Evidence over claims** — distinguish authored, reviewed, structurally validated, and runtime-tested work.
5. **Small, reviewable phases** — plan, design, implement, verify, and release with explicit checkpoints.
6. **Platform awareness** — document platform-specific features and avoid assuming unavailable tools.
7. **Responsible reuse** — preserve attribution and respect applicable third-party licenses.

## Validation

The repository includes a structural validator. It checks skill package conventions and required sections; it does not evaluate model behavior or prove runtime compatibility. GitHub Actions runs this check when relevant skill files or the validator change.

To run it locally where Python is available:

```bash
python scripts/validate_skills.py
```

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Include the intended platform, skill entry point, source/attribution notes, and a reproducible evaluation example when relevant.

## Security

See [SECURITY.md](SECURITY.md) for responsible vulnerability reporting.

## License

The repository includes an [MIT License](LICENSE). It applies to project material that the repository owner has the right to license. Third-party materials, imported packages, trademarks, and separately licensed assets remain subject to their own terms; the MIT license does not override those rights.
