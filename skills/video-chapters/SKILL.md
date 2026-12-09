---
name: video-chapters
description: This skill should be used when creating or revising YouTube video chapters and timestamps from a transcript, captions, outline, or edit timeline.
---

# Video chapters

Create chapters that help viewers navigate meaningful sections.

## Workflow
1. Prefer timestamped transcript or edit timeline. If only an outline is supplied, mark timestamps as estimates or ask for runtime/timing.
2. Run `python tools/youtube_tools.py chapters --input transcript.txt` to produce candidates.
3. Merge trivial adjacent topics; split sections when the viewer's task or subject changes.
4. Use concise, descriptive labels. Lead with the subject or outcome, not vague labels like “More” or “Final thoughts”.
5. Verify timestamps against the final export. YouTube chapter rules and formatting can change; check current platform requirements before upload.

## Output
Return a copy-ready timestamp list plus a short note identifying any estimated or unverified times. Do not invent precision or claim that generated candidates are final.
