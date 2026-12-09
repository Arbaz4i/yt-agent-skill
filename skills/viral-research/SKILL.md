---
name: viral-research
description: This skill should be used when comparing public high-performing YouTube videos, researching breakout topics, identifying repeatable creative patterns, or benchmarking competitor videos from supplied links or observations.
---

# Viral research

Research the mechanism behind a video's appeal without copying its execution.

## Workflow
1. Ask for niche, target audience, geography/language, and comparison set. Use public URLs, pasted titles, or a CSV supplied by the user.
2. Separate observed facts (title, views, duration, upload age, visible format) from interpretations (hook mechanism, emotional tension, audience promise).
3. When a CSV is available, run `python tools/youtube_tools.py compare-viral --input videos.csv`.
4. Compare outliers against the channel's normal baseline where available. A high view count alone is not evidence of an outlier without context.
5. Extract reusable patterns: topic framing, specificity, proof, format, stakes, and packaging. Propose original experiments for this channel.

## Output
Comparison table, evidence quality, patterns, 3 original test concepts, and what not to copy. Do not scrape sites, bypass access controls, claim private analytics, or reproduce another creator's script/thumbnail. If live research is requested, use only accessible public sources and cite them.
