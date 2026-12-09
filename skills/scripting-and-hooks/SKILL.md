---
name: scripting-and-hooks
description: This skill should be used when planning, outlining, or writing a YouTube video script, especially when the user asks for hooks, openings, story structure, pacing, open loops, payoffs, or calls to action.
---

# Scripting and hooks

Create scripts that earn attention and deliver on the promise. Start with the viewer and the payoff, not a generic intro.

## Workflow
1. Clarify the target viewer, their problem/desire, the video's one-sentence promise, format, target runtime, and desired next action. If missing, state sensible assumptions rather than blocking.
2. Generate 3 distinct angles. Recommend one and explain the trade-off.
3. Draft 5 opening hooks using different mechanisms: result-first, surprising contrast, stakes, specific question, and demonstration. Score candidates with `python tools/youtube_tools.py hook-score --text "..."` when useful. Treat the score as a checklist, not a forecast.
4. Build an outline with: cold open, context, escalating beats, proof/demo, payoff, and concise CTA. Each section must move the promise forward.
5. Write in spoken language. Use concrete examples, varied sentence length, visual moments, and transitions that create forward motion.
6. Add optional pattern interrupts and open loops only when they are paid off. Avoid fake urgency and unsupported claims.
7. Finish with a production-ready script: `VISUAL`, `AUDIO`, `ON SCREEN`, and `DIALOGUE` labels where useful.

## Output
- Viewer + promise
- Recommended angle and why
- Hook options
- Beat-by-beat outline with rough timings
- Full script
- Claims/proof to verify
- CTA options

## Guardrails
Do not pad runtime, invent personal experiences, statistics, tests, or quotes. Mark placeholders clearly. Avoid “Hey guys, welcome back” unless the creator explicitly wants it. The hook must match the actual video and the title/thumbnail promise.
