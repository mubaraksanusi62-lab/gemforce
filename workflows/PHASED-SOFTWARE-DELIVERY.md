# Phased Software Delivery Workflow

Use this for substantial software projects. It is approval-gated and designed to work in short, mobile-friendly sessions.

## 0. Intake
Capture the goal, audience, platform, constraints, success criteria, existing assets, and unknowns. Produce a concise project brief. Do not begin implementation while the product outcome is materially ambiguous.

## 1. Discovery and research
Activate only research and context specialists needed to inspect requirements, references, existing code, and platform limits. Record evidence, assumptions, and open questions.

**Gate:** project owner approves the brief and scope.

## 2. Experience and creative direction
Define user journeys, screen inventory, interaction states, visual concept, and design-system foundations. Prototype one representative screen before expanding the system.

**Gate:** project owner approves the experience and visual direction.

## 3. Architecture
Define stack, modules, data model, API contracts, authentication boundaries, deployment target, and key risks. Resolve shared interfaces before parallel implementation.

**Gate:** project owner approves architecture and implementation plan.

## 4. Implementation
Assign bounded frontend/backend/media tasks. Keep file ownership clear. Integrate incrementally. Do not let parallel workers edit shared files without coordination.

## 5. Verification
Run functional, responsive, accessibility, security, and performance checks proportionate to risk. Record environment, commands actually run, evidence, failures, and blocked tests.

**Gate:** project owner reviews evidence and accepts known limitations.

## 6. Release
Prepare documentation, configuration, migration/rollback notes, release summary, and post-release monitoring. Obtain approval before publishing or deploying.

## Completion rule
A phase is complete only when its deliverables meet acceptance criteria. “Written” is not “tested”; “tested locally” is not “deployed”; “deployed” is not “production-verified.”
