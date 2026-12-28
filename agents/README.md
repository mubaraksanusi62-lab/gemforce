# Agents

This directory documents agent roles used by GEMFORCE workflows.

An agent definition should specify:

- Mission and scope.
- Responsibilities and explicit non-responsibilities.
- Required inputs and expected deliverables.
- Tools or runtime capabilities it depends on.
- Handoff format and escalation conditions.
- Quality and acceptance criteria.

Role definitions describe behavior; they do not create independent agents. Parallel execution, separate contexts, tool access, and persistent state depend on the host platform or orchestration runtime.
