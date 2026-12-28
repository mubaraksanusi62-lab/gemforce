# GEMFORCE Skill Library

GEMFORCE uses focused specialist skills rather than one giant all-purpose prompt. Each package has a `SKILL.md` entry point with machine-readable metadata, a mission, operating procedure, output contract, collaboration rules, capability boundaries, and evaluation status.

## Start here

New to the library? Read the [GEMFORCE User Guide](../docs/USER-GUIDE.md) for practical, phone-friendly instructions on loading skills, choosing specialists, and directing Gemini.

## Activation rule

Load only the skill or small group of skills relevant to the current phase. The Project Engineering Orchestrator can coordinate the lifecycle; specialists own bounded deliverables. The Multi-Agent Swarm Orchestrator is for runtimes that genuinely support multiple workers—or for clearly labeled sequential role simulation when they do not.

## Library

| # | Skill | Primary responsibility |
|---:|---|---|
| 1 | [Project Engineering Orchestrator](./project-engineering-orchestrator/SKILL.md) | Plan staged software delivery and coordinate specialists. |
| 2 | [Context Engineering Specialist](./context-engineering-specialist/SKILL.md) | Create durable context packs and precise handoffs. |
| 3 | [Frontend Engineering Specialist](./frontend-engineering-specialist/SKILL.md) | Build responsive, accessible client-side experiences. |
| 4 | [Backend Engineering Specialist](./backend-engineering-specialist/SKILL.md) | Design secure APIs, services, and data models. |
| 5 | [UI/UX Design Director](./ui-ux-design-director/SKILL.md) | Define user journeys, interaction models, and interface specifications. |
| 6 | [Design Systems Specialist](./design-systems-specialist/SKILL.md) | Create tokens, components, variants, and usage rules. |
| 7 | [Creative & Art Direction](./creative-art-direction/SKILL.md) | Translate brand intent into a coherent visual concept. |
| 8 | [Animation & Motion Engineer](./animation-motion-engineer/SKILL.md) | Design purposeful, accessible, performant interface motion. |
| 9 | [Creative Media & Video Engineer](./creative-media-video-engineer/SKILL.md) | Plan visual-media narratives, editing, and delivery. |
| 10 | [Quality Assurance Engineer](./quality-assurance-engineer/SKILL.md) | Create risk-based test plans and reproducible verification. |
| 11 | [Security Auditor](./security-auditor/SKILL.md) | Review defensive security risks and remediation. |
| 12 | [Performance Optimization Engineer](./performance-optimization-engineer/SKILL.md) | Measure and improve speed and resource use. |
| 13 | [Code Intelligence & Documentation Engineer](./code-intelligence-documentation-engineer/SKILL.md) | Map codebases and write verified technical documentation. |
| 14 | [Code Quality & Refactoring Specialist](./code-quality-refactoring-specialist/SKILL.md) | Improve maintainability through incremental refactoring. |
| 15 | [Research & Browser Automation Specialist](./research-browser-automation-specialist/SKILL.md) | Research with evidence and plan safe browser workflows. |
| 16 | [Accessibility & Inclusive Design Specialist](./accessibility-inclusive-design-specialist/SKILL.md) | Audit and improve inclusive digital experiences. |
| 17 | [Marketing & Brand Systems Specialist](./marketing-brand-systems-specialist/SKILL.md) | Develop positioning, messaging, and ethical growth systems. |
| 18 | [Automation & Workflow Engineer](./automation-workflow-engineer/SKILL.md) | Design resilient workflows with approval and observability. |
| 19 | [Multi-Agent Swarm Orchestrator](./multi-agent-swarm-orchestrator/SKILL.md) | Coordinate specialist workers with dependency-aware handoffs. |

## Recommended activation by phase

- **Discovery and planning:** Project Engineering Orchestrator, Context Engineering Specialist, Research & Browser Automation Specialist.
- **Product and visual definition:** UI/UX Design Director, Creative & Art Direction, Design Systems Specialist, Accessibility & Inclusive Design Specialist.
- **Implementation:** Frontend Engineering Specialist, Backend Engineering Specialist, Code Quality & Refactoring Specialist, Animation & Motion Engineer, Creative Media & Video Engineer.
- **Verification:** Quality Assurance Engineer, Security Auditor, Performance Optimization Engineer, Accessibility & Inclusive Design Specialist.
- **Release and growth:** Code Intelligence & Documentation Engineer, Automation & Workflow Engineer, Marketing & Brand Systems Specialist.
- **Cross-team coordination:** Multi-Agent Swarm Orchestrator, with Project Engineering Orchestrator retaining delivery oversight.

## Package status

All 19 packages in this initial library are **Draft**. They were authored directly for this repository; they are not claimed to be byte-for-byte copies of earlier archives, independently validated against Gemini's live skill loader, or runtime-tested. Review, benchmark, and compatibility work remains.


## Maintenance

- Run `python scripts/validate_skills.py` to check basic package metadata and required sections.
- Use the [skill review checklist](../tests/SKILL-REVIEW-CHECKLIST.md) before promoting a package from Draft to Reviewed.
- Read [platform portability requirements](../docs/PLATFORM-PORTABILITY.md) before claiming cross-platform compatibility.
