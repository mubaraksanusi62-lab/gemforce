# Skill Activation Guide

## The core rule
Do not activate every skill on every task. Skills are specialist operating instructions, not a magic capability upgrade. Too many simultaneous instructions can create overlap, contradictory priorities, and unnecessary context load.

## Smallest useful team
- **Small code change:** relevant frontend or backend specialist; add QA when risk warrants it.
- **New product:** Project Engineering Orchestrator first; then UX/art direction; then implementation specialists; then QA, security, and accessibility as appropriate.
- **Visual prototype:** UI/UX Design Director + Creative & Art Direction + frontend; add motion only when motion is part of the brief.
- **Security review:** Security Auditor with codebase context and explicit authorized scope.
- **Complex parallel project:** Multi-Agent Swarm Orchestrator only if multiple independent workers and isolated workspaces are available.

## Activation prompt pattern
“Use [skill name] for this phase only. Objective: [goal]. Inputs: [files/context]. Constraints: [limits]. Deliverable: [artifact]. Acceptance criteria: [criteria]. Do not proceed beyond [approval gate]. Report tests actually run and unresolved risks.”

## Approval gates
Use **approve**, **revise**, or **reject** after major decisions. A specialist should stop at the agreed gate instead of assuming approval.

## Mobile-first working pattern
1. Ask the AI to inspect the current project and summarize its understanding.
2. Approve the brief and design direction before generating large amounts of code.
3. Request one coherent deliverable at a time.
4. Ask for exact files changed and a simple way to preview/test on the phone.
5. Keep a compact project context note for the next session.

## Capability reminder
A skill cannot grant Google AI Studio, Gemini, or another host new tools. Browser automation, file editing, code execution, independent agents, deployment, and persistent memory depend on the actual product/runtime and connected services.
