# DeepAgents Content Pipeline

A hierarchical AI agent system for automated bunnybethinking content generation. Orchestrates research, script writing, and content polishing across a multi-agent architecture.

## Overview

The pipeline operates in **3 levels**:

1. **Level 1: Source & Research Agent** — Fetches research papers from HuggingFace and news from smol.ai
2. **Level 2: Script Generation & Brand Voice Agent** — Creates on-brand 75-110 word scripts across 6 formats
3. **Level 3: Content Polish & Publishing Agent** — Humanizes scripts and prepares for publication

**Output:** 7 publication-ready markdown files per week (one per day)

---

## Installation

### Prerequisites
- Python 3.10+
- Anthropic API key ([get one here](https://console.anthropic.com))

### Setup

1. **Clone the repository:**
   ```bash
   git clone <repo-url>
   cd deepagents-content
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment:**
   ```bash
   cp .env.example .env  # Or rename .env template
   # Edit .env and add your ANTHROPIC_API_KEY
   ```

---

## Configuration

### Environment Variables (.env)

```env
ANTHROPIC_API_KEY=sk-ant-xxxxx           # Your Anthropic API key (required)
PROJECT_ROOT=.                           # Project root directory
SKILLS_PATH=./src/skills                 # Path to skills directory
DATA_SOURCES_PATH=./src/fetchers/data_sources
EXPORTS_PATH=./src/exports/content_generated
LLM_MODEL=claude-opus-4-1-20250805       # Claude model to use
```

---

## Usage

### Run Full Weekly Pipeline

```bash
cd src
python deepagent.py
```

This triggers:
1. Paper fetching from HuggingFace
2. News fetching from smol.ai
3. Script generation for all 7 days
4. Content humanization and polishing
5. Output to `src/exports/content_generated/week-XX-YYYY/`

### Run Individual Fetchers

**Fetch papers:**
```bash
cd src/fetchers
python paper_fetcher.py
```

**Fetch news:**
```bash
cd src/fetchers
python news_fetcher.py
```

### Custom Topic Generation

To generate scripts for a specific topic:
```python
from src.deepagent import script_generation_agent

# Pass your source data to the agent
source_data = {
    "title": "Your Topic",
    "summary": "Topic description",
    "format": "Talking Head"
}
```

---

## Project Structure

```
deepagents-content/
├── src/
│   ├── deepagent.py                 # Main orchestrator & agent definitions
│   ├── run_pipeline.py              # Legacy pipeline runner (deprecated)
│   ├── __init__.py
│   │
│   ├── fetchers/
│   │   ├── paper_fetcher.py         # HuggingFace paper fetching
│   │   ├── news_fetcher.py          # smol.ai news fetching
│   │   └── data_sources/
│   │       ├── abcsofai.md          # ABC of AI topic tracker
│   │       └── history.json         # Fetch history
│   │
│   ├── skills/                      # Agent skills (instructions & guides)
│   │   ├── bunnybethinking-voice/   # Brand voice guidelines
│   │   ├── content-pipeline/        # Pipeline orchestration skill
│   │   ├── hooks/                   # Pre-written content hooks
│   │   ├── humanizer/               # AI pattern removal skill
│   │   ├── script-writer/           # Script generation templates
│   │   └── source-fetcher/          # Source fetching instructions
│   │
│   ├── scripts/                     # Template scripts (reference)
│   │   ├── 01-mon-abc-of-ai.md
│   │   ├── 02-tue-news.md
│   │   └── ...
│   │
│   ├── week-21-2026/                # Generated weekly content
│   │   ├── 00-weekly-brief.md
│   │   ├── 01-mon-abc-of-ai.md
│   │   └── ...
│   │
│   └── exports/
│       └── content_generated/       # Final publication-ready output
│
├── 20260517/                        # Daily fetched data (auto-generated)
│   ├── papers_2026-05-17.json
│   └── news_*.txt
│
├── requirements.txt                 # Python dependencies
├── .env                             # Environment config (local, not in git)
├── .gitignore                       # Git ignore rules
└── README.md                        # This file
```

---

## Agent Architecture

### Level 1: Source & Research Agent
**Purpose:** Data collection specialist

- **Tools:** `fetch_papers()`, `fetch_news_from_smolai()`
- **Input:** Pipeline trigger
- **Output:** Structured source data (papers, news, trends)

### Level 2: Script Generation & Brand Voice Agent
**Purpose:** Content creation specialist

- **Skills:** script-writer, bunnybethinking-voice, hooks
- **Input:** Source data from Level 1
- **Output:** Raw 75-110 word scripts across 6 formats

### Level 3: Content Polish & Publishing Agent
**Purpose:** Quality assurance specialist

- **Skills:** humanizer, bunnybethinking-voice
- **Input:** Raw scripts from Level 2
- **Output:** Publication-ready markdown files

---

## Content Formats

The pipeline generates scripts in 6 formats:

1. **Talking Head** — Direct to camera with optional B-roll (45-55 sec)
2. **B-Roll with Caption** — 5 sec visual + long caption text
3. **Long Text Clip** — Text-heavy short video (5 sec)
4. **Carousel Slides** — Multi-slide social media post
5. **Stat Card** — Single image with key metric/stat
6. **Poll Story** — Interactive story-based poll

---

## Content Schedule (Weekly)

| Day | Format | Content Type | Source |
|-----|--------|-------------|--------|
| Mon | Talking Head | ABCs of AI | Topic tracker |
| Tue | B-Roll | News | smol.ai |
| Wed | Talking Head | ABCs of AI | Topic tracker |
| Thu | Talking Head | News/Take | smol.ai |
| Fri | B-Roll | Tool Testing | Internal |
| Sat | Talking Head | Mythbusting | Internal |
| Sun | Green Screen | Research Paper | HuggingFace |

---

## Skills System

Each agent has access to **Skills** — standalone instruction files that define how to execute specialized tasks.

### Available Skills

- **bunnybethinking-voice** — Brand guidelines, tone rules, word limits, banned phrases
- **script-writer** — 6 script format templates with production notes
- **hooks** — Pre-written opening lines for different content types
- **humanizer** — AI pattern detection and removal guide
- **source-fetcher** — Source validation and collection instructions
- **content-pipeline** — Full pipeline orchestration guide

Skills are loaded from `src/skills/[skill-name]/SKILL.md`

---

## Troubleshooting

### "ImportError: No module named 'deepagents'"
Make sure dependencies are installed:
```bash
pip install -r requirements.txt
```

### "ANTHROPIC_API_KEY not found"
Set the environment variable in `.env`:
```bash
ANTHROPIC_API_KEY=sk-ant-xxxxx
```

### "Failed to fetch papers from HuggingFace"
- Check internet connection
- Verify HuggingFace API is accessible
- Check API rate limits

### "Script generation timed out"
- Try generating for a single day instead of full week
- Check LLM API quota
- Increase timeout in `deepagent.py`

---

## Development

### Running Tests
```bash
# Tests coming soon
```

### Adding New Skills
1. Create new directory in `src/skills/[skill-name]/`
2. Create `SKILL.md` with skill definition
3. Reference in agent's `skills` parameter

### Adding New Fetchers
1. Create new function in `src/fetchers/`
2. Export from `deepagent.py` 
3. Add to agent's `tools` list

---

## API Reference

### Main Agent

```python
from src.deepagent import main_agent

# Stream pipeline execution
for chunk in main_agent.stream(
    {"messages": [{"role": "user", "content": "Run full weekly pipeline"}]},
    stream_mode="updates",
    config={"configurable": {"thread_id": "1"}}
):
    print(chunk)
```

### Subagents

#### Source & Research Agent
```python
from src.deepagent import source_research_agent

# Fetch this week's sources
```

#### Script Generation Agent
```python
from src.deepagent import script_generation_agent

# Generate scripts from sources
```

#### Content Polish Agent
```python
from src.deepagent import content_polish_agent

# Polish and humanize scripts
```

---

## Performance Notes

- **Paper fetching:** ~10-15 seconds (depends on HuggingFace API)
- **News fetching:** ~30-60 seconds (smol.ai site scraping)
- **Script generation (7 scripts):** ~2-5 minutes (depends on Claude latency)
- **Humanization:** ~1-2 minutes per script
- **Total pipeline:** ~5-10 minutes per week

---

## License

[Add license info]

## Contributing

[Add contribution guidelines]

## Support

For issues or questions, reach out to [contact info]
