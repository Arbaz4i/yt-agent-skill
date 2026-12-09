---
name: transcript-edit-notes
description: This skill should be used when turning a timestamped YouTube transcript, captions file, or rough cut transcript into editor-facing cut notes, b-roll suggestions, graphics, emphasis, and pacing recommendations.
---

# Transcript edit notes

Turn the words into a useful edit brief. A transcript cannot reveal what the camera captured, so label visual suggestions as suggestions.

## Workflow
1. Confirm transcript timestamp format and whether timestamps mark line starts or ends.
2. Run `python tools/youtube_tools.py edit-list --input transcript.txt` for a first-pass list.
3. Review the transcript in context. Identify dead air/fillers, repeated explanations, unclear references, long setup, strong reactions, proof moments, and transitions.
4. For each note provide timestamp, action, reason, and confidence. Separate definite transcript-based cuts from optional creative ideas.
5. Suggest b-roll, screenshots, labels, zooms, sound design, and pattern interrupts only when they clarify or emphasize the spoken point.

## Output format
| Time | Edit action | Why | Priority |
|---|---|---|---|
| 00:32 | Tighten repeated sentence | Same point is made twice | High |
| 01:14 | Consider overlay of the named feature | Helps identify the reference | Medium |

End with pacing notes and any continuity risks. Never invent footage, quote a transcript inaccurately, or remove a pause that carries emotion.
