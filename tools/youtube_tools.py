#!/usr/bin/env python3
"""Offline helper utilities for Creator Ops Claude YouTube skills."""
import argparse
import csv
import re
import sys
from pathlib import Path

TIME_RE = re.compile(r"^\s*\[?(\d{1,2}):([0-5]\d)(?::([0-5]\d))?\]?\s*(.*)$")

def parse_time(value):
    m = re.match(r"^\s*(\d{1,2}):([0-5]\d)(?::([0-5]\d))?\s*$", str(value))
    if not m:
        raise ValueError(f"Invalid timestamp: {value!r}. Use MM:SS or HH:MM:SS.")
    a, b, c = m.groups()
    if c is None:
        return int(a) * 60 + int(b)
    return int(a) * 3600 + int(b) * 60 + int(c)

def fmt_time(seconds):
    seconds = max(0, int(seconds))
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"

def read_transcript(path):
    lines = []
    for n, raw in enumerate(Path(path).read_text(encoding="utf-8-sig").splitlines(), 1):
        if not raw.strip():
            continue
        m = TIME_RE.match(raw)
        if not m:
            print(f"Warning: skipped line {n}; expected [MM:SS] text", file=sys.stderr)
            continue
        a, b, c, text = m.groups()
        secs = int(a) * 60 + int(b) if c is None else int(a) * 3600 + int(b) * 60 + int(c)
        lines.append((secs, text.strip()))
    if not lines:
        raise ValueError("No timestamped transcript lines found.")
    return sorted(lines)

def hook_score(text):
    words = re.findall(r"\b[\w'-]+\b", text)
    low = text.lower()
    score = 0
    notes = []
    if any(x in low for x in ["tested", "tried", "built", "spent", "for 7", "for a week", "in 30 days"]):
        score += 2; notes.append("specific action or time frame")
    if re.search(r"\d", text):
        score += 1; notes.append("concrete number")
    if any(x in low for x in ["but", "instead", "nobody", "wrong", "surprising", "mistake", "without", "only"]):
        score += 2; notes.append("contrast or tension")
    if any(x in low for x in ["you", "your", "why", "how", "what if"]):
        score += 1; notes.append("viewer relevance or question")
    if any(x in low for x in ["result", "saved", "lost", "changed", "failed", "worked"]):
        score += 1; notes.append("outcome or stakes")
    if 7 <= len(words) <= 22:
        score += 2; notes.append("compact spoken length")
    elif len(words) > 30:
        notes.append("long opening; consider trimming")
    if not re.search(r"\b(i|we|you|this|that|here|why|how)\b", low):
        notes.append("consider a clearer subject")
    score = min(score, 10)
    return score, notes

def lint_pair(title, thumbnail):
    issues, strengths = [], []
    t_words = re.findall(r"\w+", title)
    th_words = re.findall(r"\w+", thumbnail)
    if len(title) > 70: issues.append("Title is over 70 characters; check mobile truncation.")
    elif len(title) < 20: issues.append("Title may be too short to establish context.")
    else: strengths.append("Title length is in a workable range.")
    if len(thumbnail) > 28: issues.append("Thumbnail copy is long; simplify for phone-size readability.")
    if len(th_words) > 5: issues.append("Use fewer thumbnail words (often 0–4 is enough).")
    overlap = set(w.lower() for w in t_words) & set(w.lower() for w in th_words)
    overlap -= {"the", "a", "an", "to", "of", "and", "in", "for", "my", "i"}
    if len(overlap) >= 2: issues.append("Title and thumbnail repeat several words; make them complementary.")
    vague = {"crazy", "insane", "unbelievable", "ultimate", "amazing", "secret"}
    if any(w.lower() in vague for w in t_words) and not re.search(r"\d|specific|tested|built|made|saved|lost", title.lower()):
        issues.append("Broad hype words need a concrete detail or proof.")
    if title.strip().lower() == thumbnail.strip().lower():
        issues.append("Title and thumbnail are identical; split context and visual curiosity.")
    if not issues: strengths.append("No obvious wording or duplication issues found.")
    return strengths, issues

def cmd_hook(args):
    score, notes = hook_score(args.text)
    print(f"Heuristic hook score: {score}/10")
    print("Signals: " + (", ".join(notes) if notes else "No strong signals detected"))
    print("Use this as a revision checklist, not a performance prediction.")

def cmd_lint(args):
    strengths, issues = lint_pair(args.title, args.thumbnail)
    print("TITLE:", args.title)
    print("THUMBNAIL:", args.thumbnail)
    for x in strengths: print("✓", x)
    for x in issues: print("! ", x)
    if not issues: print("Pair looks readable at a wording level; verify visual concept and truthfulness.")

def cmd_edit(args):
    lines = read_transcript(args.input)
    print("TRANSCRIPT-BASED EDIT PASS")
    for i, (sec, text) in enumerate(lines):
        low = text.lower()
        flags = []
        if re.search(r"\b(um+|uh+|you know|like)\b", low): flags.append("Review filler / tighten if non-performative")
        if i and len(set(re.findall(r"\w+", low)) & set(re.findall(r"\w+", lines[i-1][1].lower()))) >= 4:
            flags.append("Check for repeated phrasing")
        if re.search(r"\b(here is|here's|for example|the result|step \d|first|second|finally)\b", low):
            flags.append("Potential emphasis / section beat")
        if re.search(r"\b\d+\b", text) or re.search(r"\b(phone|desk|screen|chart|map|photo|before|after)\b", low):
            flags.append("Consider relevant visual or on-screen label")
        if flags:
            print(f"{fmt_time(sec)} | {text}")
            for f in flags: print("  -", f)
    print("\nReview against the actual footage; transcript alone cannot confirm dead air or available b-roll.")

def cmd_chapters(args):
    lines = read_transcript(args.input)
    chosen = []
    markers = re.compile(r"\b(result|lesson|next|first|second|finally|so |here is|here's|step \d|why|how)\b", re.I)
    for sec, text in lines:
        if not chosen or (sec - chosen[-1][0] >= args.min_gap and markers.search(text)):
            chosen.append((sec, text))
    if chosen and chosen[0][0] != 0:
        chosen.insert(0, (0, "Introduction"))
    print("CHAPTER CANDIDATES — verify against final cut")
    for sec, text in chosen:
        label = re.sub(r"\s+", " ", text).strip()
        label = re.sub(r"^[A-Z][a-z]+,\s*", "", label)
        if len(label) > 58: label = label[:55].rsplit(" ", 1)[0] + "…"
        print(f"{fmt_time(sec)} {label}")

def cmd_retention(args):
    with open(args.input, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames: raise ValueError("CSV has no header row.")
        names = {x.lower().strip(): x for x in reader.fieldnames}
        tc = next((names[x] for x in ("timestamp", "time", "video_time", "elapsed") if x in names), None)
        rc = next((names[x] for x in ("retention", "audience_retention", "percentage", "value") if x in names), None)
        if not tc or not rc: raise ValueError("Need timestamp/time and retention columns.")
        rows = []
        for row in reader:
            try: rows.append((parse_time(row[tc]), float(row[rc].replace("%", "").strip())))
            except (ValueError, AttributeError): continue
    if len(rows) < 2: raise ValueError("Need at least two valid retention rows.")
    rows.sort()
    if max(v for _, v in rows) <= 1.0: rows = [(t, v * 100) for t, v in rows]
    changes = [(rows[i][0], rows[i][1] - rows[i-1][1], rows[i-1][1], rows[i][1]) for i in range(1, len(rows))]
    drops = sorted((x for x in changes if x[1] <= -args.dip_threshold), key=lambda x: x[1])
    rises = sorted((x for x in changes if x[1] >= args.spike_threshold), key=lambda x: -x[1])
    print(f"Rows: {len(rows)} | Range: {rows[0][1]:.1f}% to {rows[-1][1]:.1f}%")
    print("Largest drops:")
    for t, d, before, after in drops[:10]: print(f"  {fmt_time(t)}: {before:.1f}% → {after:.1f}% ({d:+.1f} pp)")
    if not drops: print("  No adjacent drop met threshold.")
    print("Largest gains:")
    for t, d, before, after in rises[:10]: print(f"  {fmt_time(t)}: {before:.1f}% → {after:.1f}% ({d:+.1f} pp)")
    if not rises: print("  No adjacent gain met threshold.")
    print("Adjacent-row differences are sensitive to sampling interval; inspect the underlying chart.")

def cmd_viral(args):
    with open(args.input, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows: raise ValueError("No video rows found.")
    def num(row, key):
        try: return float(row.get(key, "").replace(",", "").strip())
        except (ValueError, AttributeError): return None
    enriched = []
    for r in rows:
        views = num(r, "views")
        age = num(r, "published_days_ago")
        dur = num(r, "duration_seconds")
        vpd = views / max(age, 1) if views is not None and age is not None else None
        vpm = views / (dur / 60) if views is not None and dur and dur > 0 else None
        enriched.append((vpd, r, vpm))
    enriched.sort(key=lambda x: x[0] if x[0] is not None else -1, reverse=True)
    print("PUBLIC VIDEO COMPARISON — descriptive ratios only")
    for rank, (vpd, r, vpm) in enumerate(enriched, 1):
        title = r.get("title", "(untitled)")
        views = r.get("views", "?")
        print(f"{rank}. {title}")
        print(f"   Views: {views} | Views/day: {vpd:,.1f}" if vpd is not None else f"   Views: {views} | Views/day: n/a")
        if vpm is not None: print(f"   Views per video-minute: {vpm:,.1f}")
        if r.get("channel"): print(f"   Channel: {r['channel']}")
    print("Compare against each channel's baseline and account for topic, age, traffic source, and audience size.")

def main():
    p = argparse.ArgumentParser(description="Offline YouTube creator workflow helpers (standard library only).")
    sub = p.add_subparsers(dest="command", required=True)
    h = sub.add_parser("hook-score", help="Score a hook with a transparent heuristic.")
    h.add_argument("--text", required=True); h.set_defaults(func=cmd_hook)
    l = sub.add_parser("lint-pair", help="Lint title and thumbnail wording.")
    l.add_argument("--title", required=True); l.add_argument("--thumbnail", required=True); l.set_defaults(func=cmd_lint)
    e = sub.add_parser("edit-list", help="Create transcript-based edit prompts.")
    e.add_argument("--input", required=True); e.set_defaults(func=cmd_edit)
    c = sub.add_parser("chapters", help="Generate timestamped chapter candidates.")
    c.add_argument("--input", required=True); c.add_argument("--min-gap", type=int, default=45); c.set_defaults(func=cmd_chapters)
    r = sub.add_parser("retention", help="Read a retention CSV and identify adjacent changes.")
    r.add_argument("--input", required=True); r.add_argument("--dip-threshold", type=float, default=8); r.add_argument("--spike-threshold", type=float, default=5); r.set_defaults(func=cmd_retention)
    v = sub.add_parser("compare-viral", help="Compare public video observations from CSV.")
    v.add_argument("--input", required=True); v.set_defaults(func=cmd_viral)
    args = p.parse_args()
    try: args.func(args)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Error: {exc}", file=sys.stderr); return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
