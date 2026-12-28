# Skill Package Review Checklist

Use this checklist before changing a package from **Draft** to **Reviewed**.

## Structure and metadata
- [ ] Package directory uses lowercase kebab-case.
- [ ] `SKILL.md` exists and has valid YAML frontmatter.
- [ ] Name and description are concise, accurate, and unique.
- [ ] Instructions are actionable rather than generic role slogans.
- [ ] Inputs, outputs, boundaries, and completion criteria are explicit.

## Quality and safety
- [ ] Workflow is specific to the specialist's responsibility.
- [ ] It distinguishes facts, assumptions, and recommendations.
- [ ] It does not claim unavailable tools or runtime capabilities.
- [ ] It includes privacy, security, and human-approval boundaries where relevant.
- [ ] It avoids overlapping instructions that conflict with other specialists.
- [ ] It defines what evidence is required before claiming success.

## Portability
- [ ] Platform-specific features are identified.
- [ ] Instructions remain useful when optional tools are absent.
- [ ] Required connectors, APIs, or execution environments are documented.
- [ ] No platform affiliation or endorsement is implied.

## Evaluation
- [ ] At least one representative task is defined.
- [ ] Acceptance criteria are measurable.
- [ ] Tests are actually executed on a named platform/runtime.
- [ ] Failures, limitations, and test evidence are recorded.
- [ ] Status is updated honestly: Draft, Reviewed, Tested, Limited, or Deprecated.

A completed checklist is review evidence, not proof that the skill will improve every model's output.
