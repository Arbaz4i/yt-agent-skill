---
name: title-thumbnail
description: This skill should be used when brainstorming, evaluating, or improving YouTube titles and thumbnail concepts, including title-thumbnail pairs, curiosity gaps, clarity, and promise mismatch checks.
---

# Title and thumbnail pairing

Treat the title and thumbnail as one package. They should complement each other, not repeat the same sentence.

## Workflow
1. Ask for or infer the target viewer, video premise, strongest proof, and intended emotional response.
2. Create at least 5 pairs. For each, show title, thumbnail visual, 2–4 words of thumbnail copy (if any), and the question the pair makes the viewer want answered.
3. Make the title carry context; make the thumbnail carry a visual contrast, proof point, or emotion.
4. Run the pair through `python tools/youtube_tools.py lint-pair --title "..." --thumbnail "..."`.
5. Rank by clarity, specificity, truthful curiosity, mobile readability, and distinctiveness. Explain the strongest trade-off.

## Quality checks
- Can a new viewer understand the topic quickly?
- Does the package make one compelling, defensible promise?
- Does the video actually deliver that promise?
- Is thumbnail text readable at phone size and not redundant with the title?
- Does the image concept have one focal point and a clear contrast?

Never recommend misleading faces, fabricated results, fake screenshots, or exaggerated claims. Scores are heuristic prompts for revision, not click-through-rate predictions.
