---
name: retention-analysis
description: This skill should be used when analyzing YouTube audience-retention exports, CSV time-series, dips, spikes, average view duration, or when proposing edits based on viewer drop-off patterns.
---

# Retention analysis

Use the data to generate testable editing hypotheses, not confident stories about viewer psychology.

## Workflow
1. Inspect column names, units, sampling interval, and whether the data is video-level or segment-level.
2. Run `python tools/youtube_tools.py retention --input retention.csv`.
3. Identify the largest drops, recoveries, plateaus, and the first major decline. Quote exact timestamps and percentage-point changes.
4. Compare each event with the transcript or edit timeline if supplied. Without it, do not guess what happened at that moment.
5. Produce a prioritized test list: hypothesis, evidence, proposed change, expected mechanism, and what to compare next upload.

## Report
- Data quality and assumptions
- Key retention moments
- Evidence vs interpretation
- Three highest-value experiments
- What cannot be concluded

A dip does not prove a specific line caused abandonment. Account for audience mix, traffic source, video length, sample size, and normal variation. Do not imply that one chart guarantees algorithmic outcomes.
