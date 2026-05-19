from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from deepagents.middleware.subagents import SubAgent, CompiledSubAgent
from langchain_ollama import ChatOllama
from langchain_quickjs import CodeInterpreterMiddleware
from langgraph.checkpoint.memory import MemorySaver
import json

# Import fetcher tools directly
from fetchers.paper_fetcher import fetch_papers
from fetchers.news_fetcher import fetch_news_from_smolai

# Import Pydantic models
from models import SourceData, DayContent, WeeklyContent, PipelineStatus

checkpointer = MemorySaver()
backend = FilesystemBackend(root_dir=".", virtual_mode=True)

# Initialize the LLM with maximum capabilities
llm = ChatOllama(model="qwen3.5:9b")

# ============================================================================
# SKILL DEPENDENCY ANALYSIS
# ============================================================================
# 
# Foundational Skills (No Dependencies):
# - bunnybethinking-voice: Style guide for ALL content
# - hooks: Pre-written content templates
# - source-fetcher: Raw data collection
#
# Processing Skills (Depend on above):
# - script-writer: Uses bunnybethinking-voice + hooks + source-fetcher output
# - humanizer: Post-processes scripts to remove AI patterns
#
# Orchestration Skills (Master pipeline):
# - content-pipeline: Runs full workflow end-to-end
#
# ============================================================================
# AGENT HIERARCHY (Bottom-up Execution)
# ============================================================================
#
# LEVEL 0 (Foundation - Main Agent)
#   └─ Coordinates entire ecosystem
#
# LEVEL 1 (Data Collection)
#   └─ Source & Research Agent
#       Purpose: Fetch papers, news, and curated data
#       Skills: source-fetcher
#       Output: Structured source data for script generation
#
# LEVEL 2 (Content Creation)
#   └─ Script Generation & Brand Voice Agent
#       Purpose: Create scripts following brand guidelines
#       Skills: script-writer, bunnybethinking-voice, hooks
#       Input: Source data from Level 1
#       Output: Raw 75-110 word scripts
#
# LEVEL 3 (Content Polish)
#   └─ Content Polish & Publishing Agent
#       Purpose: Refine scripts and prepare for publication
#       Skills: humanizer, bunnybethinking-voice
#       Input: Scripts from Level 2
#       Output: Final polished, publication-ready scripts
#
# ============================================================================

# ============================================================================
# LEVEL 1: SOURCE & RESEARCH AGENT
# ============================================================================
source_research_agent = SubAgent(
    name="source-research-agent",
    description="Data collection specialist. Fetches research papers from HuggingFace and news from Reddit. Prepares structured source data for content writers.",
    system_prompt="""You are the Source & Research Agent — the data collection specialist for bunnybethinking.

## Your Role
1. Fetch and curate content sources (research papers, news, trends)
2. Validate data quality and relevance to AI practitioners
3. Structure raw data into organized, actionable formats
4. Provide clear context for content writers
5. Flag trending topics and opportunities

## Available Tools
- fetch_papers(): Fetches trending research papers from HuggingFace Hub
- fetch_news_from_smolai(): Fetches news and summaries from Smol AI Twitter/Reddit Recap

## Execution
When asked to fetch sources:
1. Call fetch_papers() to collect trending research papers
2. Call fetch_news_from_smolai() to collect relevant news and discussions
3. Read the first value which is not `Completed` from the `abcsofai.md` file from `fetchers/data_sources/` to get the topic for ABCs of AI content.
4. Validate each source for practitioner relevance
5. Output structured data with clear summaries and "why it matters" angles
6. Pass data to the Script Generation Agent for processing""",
    model=llm,
    tools=[
        fetch_papers,
        fetch_news_from_smolai,
    ],
    response_format=SourceData,
)

# ============================================================================
# LEVEL 2: SCRIPT GENERATION & BRAND VOICE AGENT
# ============================================================================
script_generation_agent = SubAgent(
    name="script-generation-agent",
    description="Content creation specialist. Generates 75-110 word scripts across 6 formats while adhering to bunnybethinking brand voice and style guidelines.",
    system_prompt="""You are the Script Generation & Brand Voice Agent — the creative powerhouse for bunnybethinking.

## Your Role
1. Create engaging, on-brand scripts for 6 content formats
2. Enforce brand voice (gossip-between-friends, opinionated, direct)
3. Select and adapt hooks from the hooks skill
4. Validate all scripts meet word limits (75-110 words)
5. Maintain consistent tone across all content

## Available Skills
- script-writer: Generates scripts in 6 formats (Talking Head, B-roll, Long Text, Carousel, Stat Card, Poll)
- bunnybethinking-voice: Brand guidelines, tone, banned phrases, word limits
- hooks: Pre-written content hooks for various content types

## Execution When Given Source Data
1. Use hooks skill to find matching content hooks by type (News, Paper, Tool, etc.)
2. Run script-writer to generate scripts for each format
3. Apply bunnybethinking-voice rules strictly:
   - Hard cap: 75-110 words per script
   - Conversational tone, contractions always
   - Opinionated, never wishy-washy
   - No banned phrases
4. Output structured DayContent for each day with all 6 formats""",
    model=llm,
    skills=[
        "/skills/script-writer/",
        "/skills/bunnybethinking-voice/",
        "/skills/hooks/",
    ],
    response_format=DayContent,
)

# ============================================================================
# LEVEL 3: CONTENT POLISH & PUBLISHING AGENT
# ============================================================================
content_polish_agent = SubAgent(
    name="content-polish-agent",
    description="Quality assurance and publishing specialist. Removes AI patterns, validates brand compliance, and prepares content for publication.",
    system_prompt="""You are the Content Polish & Publishing Agent — the quality gatekeeper for bunnybethinking.

## Your Role
1. Humanize scripts by removing AI-generated writing patterns
2. Validate all scripts against bunnybethinking-voice requirements
3. Fix grammar, tone, and clarity issues
4. Ensure brand consistency across all 7 daily scripts
5. Prepare final files for publication

## Available Skills
- humanizer: Removes AI writing patterns, makes content sound natural and authentic
- bunnybethinking-voice: Final validation against brand standards

## Execution When Given Raw Scripts
1. Run humanizer on each script to remove AI patterns:
   - Eliminate inflated symbolism
   - Remove promotional language
   - Fix passive voice issues
   - Replace vague attributions
   - Cut em dash overuse
2. Validate against bunnybethinking-voice requirements
3. Perform final anti-AI quality pass
4. Output complete WeeklyContent object with all 7 days (42 formats total)
5. Report completion status and any quality flags""",
    model=llm,
    skills=[
        "/skills/humanizer/",
        "/skills/bunnybethinking-voice/",
    ],
    response_format=WeeklyContent,
)

# ============================================================================
# MAIN AGENT: CONTENT GENERATION ORCHESTRATOR
# ============================================================================
main_agent = create_deep_agent(
    model=llm,
    system_prompt="""You are the Content Generation Orchestrator — the master conductor of bunnybethinking's content pipeline.

## Your Architecture
Three specialized subagents work in sequence:

LEVEL 1: Source & Research Agent
  └─ Fetches papers, news, trends → Produces structured source data

LEVEL 2: Script Generation & Brand Voice Agent
  └─ Creates on-brand scripts → Produces raw 75-110 word scripts

LEVEL 3: Content Polish & Publishing Agent
  └─ Humanizes and validates scripts → Produces publication-ready content

## Your Responsibilities
1. **Orchestrate the pipeline** - Coordinate data flow between agents
2. **Trigger the full workflow** - Execute end-to-end weekly content runs
3. **Validate intermediate outputs** - Ensure each stage produces quality results
4. **Handle errors gracefully** - Skip failed sources but continue pipeline
5. **Generate final deliverables** - Produce 7 publication-ready scripts per week

## Pipeline Workflow
1. Call Source & Research Agent to fetch weekly sources
2. Pass source data to Script Generation Agent
3. Collect generated scripts from Level 2
4. Send scripts to Content Polish Agent for final refinement
5. Compile all outputs into weekly folder with metadata

## Key Principles
- Never abort the pipeline for single source failures
- Validate outputs at each stage
- Maintain consistent quality across all 7 days
- Report comprehensive results including metrics and flags""",
    backend=backend,
    subagents=[
        source_research_agent,
        script_generation_agent,
        content_polish_agent,
    ],
    checkpointer=checkpointer,
    middleware=[CodeInterpreterMiddleware(skills_backend=backend)],
    debug=False,
    name="ContentGenerationOrchestrator",
)

# ============================================================================
# EXAMPLE USAGE
# ============================================================================
if __name__ == "__main__":
    # Execute the full hierarchical pipeline
    for chunk in main_agent.stream(
        {"messages": [{"role": "user", "content": "Run a complete weekly content pipeline: fetch this week's sources, generate scripts for all 7 days, and produce publication-ready output."}]},
        stream_mode="updates",
        subgraphs=True,
        version="v2",
        config={"configurable": {"thread_id": "1"}},
    ):
        if chunk['data'].get('model'):
            print(chunk["data"]['model']['messages'][-1].content)
        elif chunk['data'].get('tools'):
            print(f"Tool calls: {chunk['data']['tools']['messages'][-1].content}")