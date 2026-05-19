---
name: content-pipeline
description: >
  Use this skill to run the full weekly content generation pipeline for bunnybethinking.
  Triggers on: "generate this week's content", "run the pipeline", "create weekly scripts",
  "bunnybethinking weekly run", or any command to produce the full 7-script weekly dump.
  This is the master orchestrator — it calls source-fetcher, script-writer, and
  bunnybethinking-voice in sequence and outputs 7 .md files into a weekly folder.
---

# Content Pipeline Skill — Master Orchestrator

Runs the full bunnybethinking weekly content pipeline end to end. One command in,
7 scripts out. No manual intervention required after trigger.

---

## Pipeline Overview

```
TRIGGER
  └─> source-fetcher       (fetch paper + news)
        └─> topic-planner  (assign topics to days)
              └─> script-writer × 7  (generate each script)
                    └─> humanizer    (remove AI writing patterns)
                          └─> file-writer  (dump .md files)
```

---

## Step 1 — Fetch Sources

Load and run the `source-fetcher` skill. Collect:
- 1 research paper (HuggingFace trending, weekly filter, #1)
- 2–3 news items (smol.ai, filtered for signal)

If source-fetcher returns errors, note them and continue with available data.
Do not abort the pipeline for a single source failure.

---

## Step 2 — Topic Planning

Using the fetched sources plus Claude's knowledge of current AI trends, assign
topics and formats to all 7 days. Follow this fixed schedule:

| Day | Slot | Format | Content Type | Funnel | Source |
|-----|------|--------|-------------|--------|--------|
| Mon | 01 | ABCs of AI | Authority | TOFU | source-fetcher |
| Tue | 02 | News | Story Telling | MOFU | smol.ai |
| Wed | 03 | ABCs of AI | Authority | TOFU | source-fetcher |
| Thu | 04 | News | Story Telling | MOFU | smol.ai |
| Fri | 05 | Tool Testing | Story Telling | TOFU | Ask User for Tool name |
| Sat | 06 | Myth Bust | Authority | TOFU | Claude decides |
| Sun | 07 | Research Paper | Authority | BOFU | HuggingFace paper |

### Topic Planning Rules

**For Claude-decided slots (Tue, Thu, Fri, Sat):**
- Sat (Myth Bust): Pick a common misconception about AI and bust it with evidence.
  Must be defensible, not just edgy. Do a web search to confirm it's a real misconception.

**Avoid repeating** the same topic angle two weeks in a row.
**Avoid jargon autopsy** on the same term within 6 weeks.

### Topic Plan Output

Before generating scripts, output the week's plan for transparency:

```
=== WEEK [N] CONTENT PLAN ===
Generated: [date]

01 MON | ABCs of AI   | TOFU  | [topic]
02 TUE | News     | MOFU  | [topic]
03 WED | ABCs of AI   | TOFU  | [topic]
04 THU | News     | MOFU  | [topic]
05 FRI | Tool Testing | TOFU  | [topic]
06 SAT | Myth Bust | TOFU  | [topic]
07 SUN | Research Paper | BOFU  | [paper title short]

Sources used:
- Paper: [title]
- News 1: [headline]
- News 2: [headline]
==============================
```

---

## Step 3 — Script Generation

For each of the 7 slots, call the `script-writer` skill with:
- The assigned topic
- The assigned format
- The assigned content type and funnel stage
- The source material (for news/paper slots)

Generate all 7 scripts sequentially. Do not skip slots.

After each script, run the `humanizer` skill to strip AI writing patterns.

---

## Step 4 — File Output

Create a folder named: `week-[ISO_WEEK_NUMBER]-[YEAR]/`

Example: `week-19-2026/`

Inside, create 7 files named:

```
week-19-2026/
├── 01-mon-abc-of-ai.md
├── 02-tue-news.md
├── 03-wed-abc-of-ai.md
├── 04-thu-news.md
├── 05-fri-tool-testing.md
├── 06-sat-myth-bust.md
└── 07-sun-research-paper.md
```

Each file follows the standard script output format from `script-writer`:
- METADATA block
- SCRIPT block
- PRODUCTION NOTES block


Also create an **8th summary file**:

```
00-weekly-brief.md
```
Create all these in the folder where claude is open. Not in `.claude`

### Weekly Brief Format

```
# bunnybethinking — Week [N] Brief
Generated: [date]

## Content Plan
[paste the topic plan table]

## Sources
**Paper:** [title] — [HF URL]
**News 1:** [headline] — [smol.ai date]
**News 2:** [headline] — [smol.ai date]

## Notes for Pavan
- [Any flags: low-confidence news, fallback sources used, etc.]
- [Any suggested swaps if a topic feels weak]
- [Production reminders: greenscreen setup for Sunday, etc.]

## Filming Order Suggestion
[Suggest most efficient filming order based on format — e.g., batch all drive talks
in one session, talking heads in another]
```

---

## Step 5 — Completion

After all files are written, output a final summary:

```
✅ PIPELINE COMPLETE — Week [N]

Files written to: week-[N]-[YEAR]/
  00-weekly-brief.md
  01-mon-abc-of-ai.md
  02-tue-news.md
  03-wed-abc-of-ai.md
  04-thu-news.md
  05-fri-tool-testing.md
  06-sat-myth-bust.md
  07-sun-research-paper.md

Total word count: [X] words across 7 scripts
Avg script length: [X] words
Sources: HuggingFace ✅ / smol.ai ✅ (or fallback flags)
```

---

## Error Handling

| Error | Behaviour |
|-------|-----------|
| Source fetch fails entirely | Generate 5 scripts from Claude knowledge, flag 2 as needing manual source |
| Script exceeds 110 words | Rewrite and cut — do not deliver over-length scripts |
| Humanizer unavailable | Skip humanizer pass, add note in weekly brief |
| Topic repeats recent week | Replace with next best option, note in weekly brief |
| File write fails | Output all scripts to stdout as fallback |

---