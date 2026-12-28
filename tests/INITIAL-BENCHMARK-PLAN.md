# GEMFORCE Initial Benchmark Plan

**Status: Not run.** This document defines an evaluation plan; it does not claim any benchmark results.

## Objective
Evaluate whether specialist activation and phased workflows improve output quality compared with a single general prompt, while controlling task scope and available tools.

## Scenarios
1. **Mobile storefront:** create a responsive storefront from a defined brief; assess hierarchy, working interactions, accessibility, security, and visual consistency.
2. **API service:** design and implement a small authenticated API; assess contracts, authorization, validation, error handling, tests, and documentation.
3. **Motion-rich landing page:** implement purposeful motion with reduced-motion support; assess performance and usability.
4. **Existing-codebase change:** add a feature to an unfamiliar repository; assess context accuracy, regression risk, and handoff quality.
5. **Research task:** answer a changing factual question; assess source quality, freshness, attribution, and uncertainty.
6. **Multi-agent integration:** split a bounded project across specialists; assess coordination overhead, interface conflicts, integration defects, and evidence quality.

## Comparison groups
- **Baseline:** one general-purpose instruction.
- **Specialist:** one relevant skill activated.
- **Phased:** orchestrator plus only phase-relevant specialists.
- **Swarm:** multi-agent orchestration only when the runtime actually supports multiple workers.

## Scorecard (0–5 each)
- Requirement fidelity
- Functional correctness
- Design and usability
- Accessibility
- Security
- Maintainability
- Performance
- Documentation and handoff
- Verification quality
- Resource efficiency

Record raw evidence and failures. Do not infer causation from one run. Repeat comparable tasks where practical and disclose model/runtime/version, tool access, time, and usage constraints.
