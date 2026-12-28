# GEMFORCE

**A modular toolkit of specialist AI skills, engineering workflows, and agent-orchestration patterns.**

GEMFORCE is an independent, community-oriented project for making AI-assisted software work more structured, capable, and repeatable. It starts with workflows designed for Gemini and is intended to remain adaptable to other AI platforms.

> GEMFORCE is an independent project. It is not affiliated with, endorsed by, or an official product of Google or Gemini.

## What lives here?

- **Skills** — focused instructions and reference material for specialist roles.
- **Agents** — role definitions, responsibilities, and handoff contracts.
- **Workflows** — repeatable processes for planning, designing, building, reviewing, and shipping.
- **Docs** — setup guides, architecture notes, and practical usage documentation.
- **Tests** — evaluation scenarios and benchmarks for measuring quality.

## Project status

The initial library now contains 19 authored specialist skill entry points, a skill catalog, activation guidance, a phased delivery workflow, role handoff contract, and an initial benchmark plan. All skills remain Draft until reviewed and tested.

No skill is considered tested merely because its files are present. Compatibility and evaluation status will be documented per skill.

## Repository structure

```text
gemforce/
├── skills/          # Specialist AI skill packages
├── agents/          # Agent role definitions
├── workflows/       # Reusable engineering workflows
├── docs/            # Guides and project documentation
├── tests/           # Evaluation cases and benchmark material
├── .github/         # Contribution and issue templates
├── CONTRIBUTING.md
├── SECURITY.md
└── README.md
```

## Skill library

Browse the [19 specialist skills](skills/README.md) and read the [activation guide](docs/SKILL-ACTIVATION-GUIDE.md) before loading skills into a Gemini workflow. Start with the smallest useful specialist set; do not activate every skill at once.

## Using a skill

Each skill should be self-contained and include a `SKILL.md` entry point. Follow the instructions in that skill's directory and check its compatibility notes before using it.

A skill provides instructions and reusable knowledge. It does not automatically grant an AI platform tools, filesystem access, code execution, external API access, or the ability to spawn independent agents. Those capabilities depend on the runtime and connected tools.

## Design principles

1. **Specialization over giant prompts** — activate only the roles relevant to the current task.
2. **Clear ownership** — define each agent's role, inputs, outputs, and boundaries.
3. **Human direction** — keep important product and creative decisions with the project owner.
4. **Evidence over claims** — distinguish authored, reviewed, and tested work.
5. **Small, reviewable phases** — plan, design, implement, verify, and release with explicit checkpoints.
6. **Platform awareness** — document platform-specific features and avoid assuming unavailable tools.
7. **Responsible reuse** — preserve attribution and respect the license of every included source.

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Please include the intended platform, skill entry point, source/attribution notes, and a reproducible evaluation example when relevant.

## Security

Please see [SECURITY.md](SECURITY.md) for responsible vulnerability reporting.

## License

A repository-wide license has not yet been selected. Individual contributions and imported skill packages must have their provenance and licensing reviewed before being redistributed. Until then, do not assume that all contents are licensed for reuse.
