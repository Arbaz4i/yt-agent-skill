# Creator Ops — Claude YouTube Skill Pack

A practical, local-first pack of **11 Claude skills** for planning and running a YouTube channel. MIT licensed. No account connection, signup, API key, analytics login, telemetry, or paid dependency is required.

The skills help with scripting and hooks, title/thumbnail packaging, transcript-based edit notes, retention analysis, Shorts, SEO, chapters, comments, planning, viral research, and channel audits.

> **Nothing in this pack publishes, schedules, uploads, edits, or changes a YouTube account.** It produces drafts, checklists, analysis, and local files only. You decide what to use and publish.

## Install

### Claude Code — one project

Unzip this repository, open the folder in Claude Code, and copy `skills/` into your project's `.claude/skills/` directory:

```bash
mkdir -p .claude/skills
cp -R skills/* .claude/skills/
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force .claude/skills
Copy-Item skills/* .claude/skills/ -Recurse
```

Restart or reopen the Claude Code session if the skills do not appear. Invoke a skill with its slash command (for example `/scripting-and-hooks`) or ask Claude naturally.

### Personal Claude Code install

Copy the skill folders to `~/.claude/skills/`:

```bash
mkdir -p ~/.claude/skills
cp -R skills/* ~/.claude/skills/
```

### Other Claude skill directories

Copy the individual skill folders, each containing `SKILL.md`, into the skills directory supported by your Claude environment. The folder structure is portable; exact discovery behavior depends on the host product.

## Requirements

- Skills: Claude with skill support.
- Python helpers: Python 3.9+; standard library only.
- No network access is needed by the scripts. Viral research is deliberately research-assisted: give Claude public URLs, copied public data, or your own notes. This pack does not scrape YouTube or access private analytics.

Run helper commands from the repository root:

```bash
python tools/youtube_tools.py --help
```

## The 11 skills

| Skill | What it does | Typical request |
|---|---|---|
| `scripting-and-hooks` | Video angle, outline, full script, hook options, open loops, payoff and CTA | “Write an 8-minute script about…” |
| `title-thumbnail` | Pair title promise with thumbnail concept; lint clarity, curiosity and mismatch | “Give me 5 title/thumbnail pairs” |
| `transcript-edit-notes` | Turn a transcript with timestamps into an actionable edit list | “Make editor notes from this transcript” |
| `retention-analysis` | Read retention CSVs, identify dips/spikes and produce cautious hypotheses | “Analyze this audience retention export” |
| `shorts-ideas` | Find standalone short-form angles and draft short scripts from long-form material | “Find 8 Shorts in this transcript” |
| `youtube-seo` | Search intent, description, tags/phrases, metadata and packaging alignment | “Build the metadata for this upload” |
| `video-chapters` | Create useful, accurate chapter timestamps from transcript or outline | “Make chapters from this transcript” |
| `comment-management` | Categorize comments, surface audience language and draft replies | “Cluster these comments and suggest replies” |
| `content-planning` | Build sustainable calendars, series and production plans | “Plan the next four weeks” |
| `viral-research` | Compare public high-performing videos and extract transferable patterns without copying | “Compare these five videos” |
| `channel-audit` | Run a structured channel review from supplied public and first-party data | “Audit my channel from these exports” |

## Python tools

All commands print readable output and support `--help`. They work offline and never contact YouTube.

### Score hooks

```bash
python tools/youtube_tools.py hook-score --text "I tested five ways to..."
```

A transparent heuristic (specificity, stakes, curiosity, clarity, brevity). It is a drafting aid, not a prediction of views.

### Lint a title + thumbnail pair

```bash
python tools/youtube_tools.py lint-pair --title "I Tried 7 Days Without..." --thumbnail "DAY 1 vs DAY 7"
```

Checks length, vague phrasing, repeated wording, and whether the title and thumbnail appear to make the same promise.

### Transcript to edit list

Input format: one timestamped utterance per line, such as `[00:12] I thought this would be easy.`

```bash
python tools/youtube_tools.py edit-list --input examples/transcript.txt
```

Flags likely edit opportunities: pauses/fillers, repeated phrases, transitions, visual nouns/numbers, and possible emphasis moments. It does not understand footage or make final editorial decisions.

### Generate chapters

```bash
python tools/youtube_tools.py chapters --input examples/transcript.txt --min-gap 45
```

Creates chapter candidates from timestamped transcript lines. Review wording and timestamps before publishing.

### Read a retention CSV

Expected columns: `timestamp` or `time` and `retention` (percentage or fraction). Optional `views` is ignored.

```bash
python tools/youtube_tools.py retention --input examples/retention.csv --dip-threshold 8
```

Reports the largest drops and gains between adjacent rows. CSV exports vary; normalize column names and confirm whether retention is expressed as 0–1 or 0–100.

### Compare public/viral videos

Input CSV columns: `title,views,duration_seconds,published_days_ago,channel` (only title and views required).

```bash
python tools/youtube_tools.py compare-viral --input examples/viral-videos.csv
```

Compares supplied observations using views-per-day and views-per-minute where possible. These are rough descriptive ratios, not causal explanations or a universal viral score.

## How to get good outputs

1. Give the skill a specific viewer, topic, format, runtime and channel goal.
2. Supply source material where possible: transcript, title ideas, retention CSV, comment export, or public video observations.
3. Ask for assumptions to be separated from evidence.
4. Iterate on one decision at a time: angle → hook → structure → package → edit.
5. Review factual claims, rights, sponsor disclosures, and platform policies yourself.

## Privacy and safety

- No credentials, cookies, account integrations, network calls, telemetry, or auto-publishing code.
- Use public data or files you choose to provide. Remove personal information from comment exports before sharing.
- Drafted replies are suggestions only. Never treat sentiment classification as a moderation decision.
- Do not copy another creator's script, thumbnail, branding, or distinctive creative expression. Research patterns; make original work.
- Retention and viral comparisons are descriptive. They cannot prove why a viewer clicked, stayed, or left.

## Project layout

```text
creator-ops-claude-skills/
├── LICENSE
├── README.md
├── skills/
│   ├── scripting-and-hooks/SKILL.md
│   ├── title-thumbnail/SKILL.md
│   ├── transcript-edit-notes/SKILL.md
│   ├── retention-analysis/SKILL.md
│   ├── shorts-ideas/SKILL.md
│   ├── youtube-seo/SKILL.md
│   ├── video-chapters/SKILL.md
│   ├── comment-management/SKILL.md
│   ├── content-planning/SKILL.md
│   ├── viral-research/SKILL.md
│   └── channel-audit/SKILL.md
├── tools/youtube_tools.py
└── examples/
```

## Claude skill format

Each skill is a directory with a `SKILL.md` file and YAML frontmatter containing `name` and `description`. Skills use progressive disclosure: concise metadata for discovery, then the workflow and helper references in the body. This follows Anthropic's current skill authoring guidance; see links below.

- [Claude Code: Extend Claude with skills](https://code.claude.com/docs/en/skills)
- [Claude Platform: Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

## License

MIT. See [LICENSE](LICENSE).
