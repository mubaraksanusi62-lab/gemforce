# Platform Portability

GEMFORCE is Gemini-first in its initial design, but it aims to keep specialist workflows portable.

## Portable by default
The core of a skill should be expressed as clear role instructions, task procedures, output contracts, review criteria, and safety boundaries. Avoid assuming a specific tool is always available.

## Declare platform dependencies
A skill must explicitly identify any dependency on:
- File upload or repository access
- Browser search or browser interaction
- Code execution or terminal access
- Image, audio, or video generation
- External APIs or connected applications
- Persistent memory or scheduled/background execution
- Independent agents, isolated workspaces, or shared state

## Graceful degradation
When a capability is unavailable, the skill should:
1. State the missing capability.
2. Continue with the safe portion of the task.
3. Offer a manual or sequential alternative.
4. Avoid claiming the unavailable action was completed.

## Compatibility status
Do not label a skill “Gemini compatible” or “portable” based solely on its wording. Record the exact host product, model/runtime, version or date, available tools, test scenario, and observed result.
