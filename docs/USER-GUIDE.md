# GEMFORCE User Guide

A practical, phone-friendly guide to directing Gemini with GEMFORCE.

## 1. What GEMFORCE does

GEMFORCE is a library of specialist instructions and repeatable workflows. A skill gives Gemini a focused role, process, and expected deliverable. It helps structure the work; it does not automatically add tools, grant permissions, or create independent agents.

Think of it this way:
- **You** are the project owner and director.
- **The orchestrator** plans the work and coordinates phases.
- **Specialists** handle bounded tasks.
- **You** review decisions and approve each important stage.

## 2. Start with the right skill

Choose skills by the work that needs doing now—not by how many are available.

| Your task | Start with |
|---|---|
| Plan a new app or substantial feature | Project Engineering Orchestrator |
| Clarify requirements and preserve project context | Context Engineering Specialist |
| Plan screens and user journeys | UI/UX Design Director |
| Set the visual style and creative concept | Creative Art Direction |
| Define reusable UI components and tokens | Design Systems Specialist |
| Build the interface | Frontend Engineering Specialist |
| Build APIs, data models, or server logic | Backend Engineering Specialist |
| Add purposeful interface animation | Animation & Motion Engineer |
| Review bugs and test behavior | Quality Assurance Engineer |
| Review security risks | Security Auditor |
| Improve speed | Performance Optimization Engineer |
| Improve code structure | Code Quality & Refactoring Specialist |
| Document an existing codebase | Code Intelligence & Documentation Engineer |
| Review accessibility | Accessibility & Inclusive Design Specialist |
| Research a topic or plan browser tasks | Research & Browser Automation Specialist |
| Plan media, video, or visual storytelling | Creative Media & Video Engineer |
| Plan marketing and brand messaging | Marketing & Brand Systems Specialist |
| Design repeatable automations | Automation & Workflow Engineer |
| Coordinate genuinely independent workers | Multi-Agent Swarm Orchestrator |

Use one skill for a focused task. Use a small team when the task genuinely crosses disciplines.

## 3. Load a skill in Gemini

1. Open the skill's `SKILL.md` in this repository.
2. Copy its full contents, or download the file and attach it if your Gemini experience supports file attachments.
3. Add it to the relevant Gemini conversation or supported Gem/instruction setup.
4. State the task, relevant project context, constraints, and expected output.
5. Ask Gemini to confirm the role and summarize its understanding before substantial work begins.

The exact loading method depends on the Gemini product and features available in your account. A skill file is instruction content; it is not automatically installed as executable software.

## 4. The director's workflow

Use this sequence for a new product or substantial feature:

1. **Brief:** explain the goal, audience, problem, and constraints.
2. **Plan:** ask the Project Engineering Orchestrator to break the work into phases and define acceptance criteria.
3. **Approve:** correct the plan before design or implementation.
4. **Design:** use the UX, art direction, and design-system specialists that the project needs.
5. **Approve:** review the proposed screens, style, and interactions.
6. **Build:** activate the relevant frontend and/or backend specialist.
7. **Verify:** use QA, security, accessibility, and performance specialists as appropriate.
8. **Release:** review the final result, documentation, and known limitations.

Do not ask every specialist to work on every phase. Pass the approved output from one phase into the next.

## 5. Copy-and-use prompts

### Start a project

> Act as my Project Engineering Orchestrator using the GEMFORCE skill instructions. First inspect my brief and identify missing information. Produce a phased plan, the specialists needed in each phase, deliverables, risks, and acceptance criteria. Do not start implementation. Stop and wait for my approval.

### Activate one specialist

> Use the **[skill name]** for this phase only. Objective: [what I need]. Context: [relevant project details]. Constraints: [requirements and limits]. Deliverable: [specific output]. Acceptance criteria: [how I will judge it]. Ask before making important assumptions. Do not move to the next phase without approval.

### Request a handoff

> Summarize the completed work for the next specialist. Include decisions made, files or artifacts changed, constraints, unresolved questions, risks, and exact next steps. Do not claim checks or tests that were not performed.

### Review the result

> Review this deliverable against the agreed acceptance criteria. Separate confirmed facts, issues, assumptions, and unverified items. Give me the most important fixes first. Do not silently rewrite the original brief.

## 6. Your director rules

Keep these rules in your project conversation:

- I am the project owner; I make final decisions.
- Do not change my core vision without asking.
- Work in clear phases with one defined deliverable at a time.
- Use only the specialists relevant to the current phase.
- Define acceptance criteria before implementation.
- Do not invent business facts, requirements, or missing content.
- Show me the result and explain important trade-offs.
- Never claim something works or was tested unless it was actually checked.
- Stop at approval gates and wait for my decision.
- Prefer quality, consistency, usability, and maintainability over rushing.

Useful review responses are **APPROVE**, **REVISE**, and **REJECT**. Explain what needs changing when you choose revise or reject.

## 7. Working from a phone

- Keep one main conversation per project when practical.
- Keep a short project brief with the goal, design decisions, stack, current phase, and next task.
- Ask for small, complete deliverables rather than huge unreviewable code dumps.
- Request filenames and clear instructions for where code belongs.
- Ask for a preview or test method that works with the tools available on your phone.
- Before starting a new conversation, ask Gemini for a compact handoff note and save it with your project context.

## 8. Know the capability boundary

GEMFORCE skills do not, by themselves, provide filesystem access, code execution, browser automation, deployment, external APIs, persistent memory, or real parallel agents. Those capabilities depend on the host product, enabled tools, permissions, and connected services.

If the runtime cannot perform an action, ask it to say so and provide the best usable artifact or manual next step. A role-played team is not the same as independently running agents.

## 9. Learn GEMFORCE one mission at a time

A simple practice sequence:

1. **Choose:** given a task, select the smallest useful skill set.
2. **Brief:** write a clear objective, constraints, and deliverable.
3. **Direct:** set an approval gate and acceptance criteria.
4. **Handoff:** pass a concise context note to the next specialist.
5. **Review:** compare the output with the criteria and request a focused revision.

You do not need to master all 19 skills at once. Learn to choose and direct one specialist well, then add complexity as your projects need it.
