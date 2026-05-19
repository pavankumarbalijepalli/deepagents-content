---
name: source-fetcher
description: >
  Use this skill to fetch and filter weekly content sources for the bunnybethinking
  content pipeline. Triggers on: "fetch this week's sources", "get the paper", "pull
  smol.ai news", "fetch content sources", or when the content-pipeline skill initiates
  a weekly run. Returns structured source data ready for script generation.
---

# Source Fetcher Skill

Fetches and filters the two primary content sources for bunnybethinking's weekly
pipeline: one research paper from HuggingFace and curated news from smol.ai.

---

## Source 1 — Research Paper (HuggingFace Daily Papers)

### Target Python Script
```
conda activate kuwt
python /fetchers/paper_fetcher.py
```

### Fetch Instructions
1. The python script will automatically fetch the top 3 trending papers from HuggingFace's daily papers endpoint.
2. Papers are stored in a local JSON file named `papers_[YYYY-MM-DD].json` for record-keeping.
3. From the fetched papers, select the one with the highest relevance to practitioners (e.g., model releases, agent frameworks, tool launches, research that affects practitioners)
4. Extract the title, summary, and ArXiv ID (if available) for the selected paper.

### Output Format
```
PAPER
-----
Title: [title]
Summary: [full summary]
ArXiv ID: [id if available]
why it matters: [1 sentence on practical impact]
```

---

## Source 2 — AI News (smol.ai newsletter)

### Target Python Script
```
conda activate kuwt
python /fetchers/news_fetcher.py
```

### Fetch Instructions
1. Fetch the latest AI news from the local folder where the `news_fetcher` script saves the content.
2. The script saves the news content in a text file named `news_[news_id].txt` for record-keeping.
3. Parse the news content to extract individual news items.
4. Filter news items to select the top 2–3 most relevant and impactful stories for practitioners, prioritizing:
   - New model releases or updates
   - Agent frameworks and tool launches
   - Research with clear practical implications
   - Industry partnerships or acquisitions that affect the AI landscape
5. If the news id is "not much happened", ignore that news.

### Output Format
```
NEWS ITEMS
----------
Item 1:
  Headline: [short headline]
  Source: smol.ai [date]
  Summary: [2–3 sentences, plain English]
  Why it matters: [1 sentence, practical impact]
  Script angle: [suggested take or hook direction]

Item 2:
  [same structure]

Item 3 (optional):
  [same structure]
```

---

## Source 3 — ABCs of AI (Fundamentals)

### Target Python Script
```
conda activate kuwt
python /fetchers/abcsofai.py
```

### Fetch Instructions
Will Directly return the Topic on which the ABCs of AI episode will be based on.

### Output Format
```
ABCs of AI
----------
Topic: [topic name]
```

---

## Combined Output

After fetching both sources, return a single structured block:

```
=== WEEKLY SOURCES ===
Fetch Date: [YYYY-MM-DD]
Week: [ISO week number]

--- PAPER ---
[paper output block]

--- NEWS ---
[news items output block]

=== END SOURCES ===
```

This output is consumed directly by the `script-writer` and `content-pipeline` skills.

---

## Error Handling

| Situation | Action |
|-----------|--------|
| HuggingFace down | Use arxiv fallback, note in output |
| smol.ai down | Use therundown.ai fallback, note in output |
| No valid news after filter | Return 1 item minimum, flag low-confidence |
| Paper abstract too technical | Summarize in plain English, keep original abstract |
| Network timeout | Retry once, then return partial output with error flag |
