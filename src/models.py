"""
Pydantic models for structured agent outputs.
Defines content formats for bunnybethinking content generation pipeline.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ============================================================================
# FORMAT 1: TALKING HEAD
# ============================================================================
class TalkingHead(BaseModel):
    """Direct-to-camera format with optional B-roll."""
    format: str = Field(default="Talking Head", description="Content format")
    script: str = Field(..., description="Main script 75-110 words")
    duration_seconds: int = Field(default=45, description="Estimated duration in seconds")
    production_notes: str = Field(..., description="Production and B-roll instructions")
    visual_elements: List[str] = Field(default=[], description="Visual B-roll elements to show")
    text_overlays: List[str] = Field(default=[], description="Text overlays for key points")


# ============================================================================
# FORMAT 2: B-ROLL WITH CAPTION (5 SEC VISUAL + LONG TEXT)
# ============================================================================
class BRollCaption(BaseModel):
    """5 second B-roll with long caption text."""
    format: str = Field(default="B-Roll Caption", description="Content format")
    visual_hook: str = Field(..., description="5-7 word visual hook to draw attention")
    broll_description: str = Field(..., description="Description of B-roll clip needed")
    duration_seconds: int = Field(default=5, description="B-roll duration")
    caption_text: str = Field(..., description="Long caption text (75-110 words)")
    text_animation: str = Field(default="scroll", description="How text animates (scroll, fade, type)")
    music_vibe: str = Field(default="upbeat", description="Suggested music vibe")


# ============================================================================
# FORMAT 3: LONG TEXT CLIP
# ============================================================================
class LongTextClip(BaseModel):
    """Text-heavy short video (5 sec)."""
    format: str = Field(default="Long Text Clip", description="Content format")
    headline: str = Field(..., description="Main headline (10-15 words)")
    body_text: str = Field(..., description="Body text (75-110 words)")
    duration_seconds: int = Field(default=5, description="Video duration")
    visual_background: str = Field(..., description="Background visual (color, texture, clip)")
    text_size: str = Field(default="large", description="Text size (small, medium, large)")
    animation_style: str = Field(default="pop-in", description="How text appears (pop-in, fade, slide)")
    emphasis_phrases: List[str] = Field(default=[], description="Phrases to emphasize/highlight")


# ============================================================================
# FORMAT 4: CAROUSEL SLIDES
# ============================================================================
class CarouselSlide(BaseModel):
    """Individual slide for carousel posts."""
    slide_number: int = Field(..., description="Slide number in carousel")
    headline: str = Field(..., description="Slide headline (5-10 words)")
    body_text: str = Field(..., description="Slide text (20-40 words)")
    visual_elements: List[str] = Field(default=[], description="Visual elements on slide")
    call_to_action: Optional[str] = Field(default=None, description="CTA for this slide")


class Carousel(BaseModel):
    """Multi-slide carousel post."""
    format: str = Field(default="Carousel", description="Content format")
    title: str = Field(..., description="Carousel title/theme")
    slides: List[CarouselSlide] = Field(..., description="List of carousel slides")
    total_text_words: int = Field(..., description="Total words across all slides")
    design_notes: str = Field(default="", description="Design and layout notes")


# ============================================================================
# FORMAT 5: STAT CARD
# ============================================================================
class StatCard(BaseModel):
    """Single image with key metric/statistic."""
    format: str = Field(default="Stat Card", description="Content format")
    primary_stat: str = Field(..., description="Main stat/number (e.g., '18.3x faster')")
    context_line: str = Field(..., description="Context line (10-20 words)")
    explanation: str = Field(..., description="Explanation of why it matters (30-50 words)")
    source_attribution: str = Field(..., description="Source attribution")
    visual_style: str = Field(default="minimal", description="Visual style (minimal, colorful, dark)")
    stat_color: str = Field(default="primary", description="Color for stat highlight")
    icon_suggestion: Optional[str] = Field(default=None, description="Suggested icon")


# ============================================================================
# FORMAT 6: POLL STORY
# ============================================================================
class PollStory(BaseModel):
    """Interactive story-based poll."""
    format: str = Field(default="Poll Story", description="Content format")
    poll_question: str = Field(..., description="Poll question (10-15 words)")
    poll_setup: str = Field(..., description="Setup/context for poll (30-50 words)")
    option_a: str = Field(..., description="Option A for poll (3-7 words)")
    option_b: str = Field(..., description="Option B for poll (3-7 words)")
    follow_up_hook: str = Field(..., description="Hook to share results (20-30 words)")
    engagement_note: str = Field(..., description="Notes on expected engagement")


# ============================================================================
# DAY CONTENT (ALL 6 FORMATS)
# ============================================================================
class DayContent(BaseModel):
    """All 6 content formats for a single day."""
    day: str = Field(..., description="Day of week (Monday-Sunday)")
    date: str = Field(..., description="Date (YYYY-MM-DD)")
    content_type: str = Field(..., description="Content type (ABCs of AI, News, Tool Testing, Mythbusting, Research Paper)")
    topic: str = Field(..., description="Main topic/headline")
    source: str = Field(..., description="Content source (smol.ai, HuggingFace, Internal, etc.)")
    
    # All 6 formats
    talking_head: TalkingHead = Field(..., description="Format 1: Talking Head")
    broll_caption: BRollCaption = Field(..., description="Format 2: B-Roll Caption")
    long_text_clip: LongTextClip = Field(..., description="Format 3: Long Text Clip")
    carousel: Carousel = Field(..., description="Format 4: Carousel Slides")
    stat_card: StatCard = Field(..., description="Format 5: Stat Card")
    poll_story: PollStory = Field(..., description="Format 6: Poll Story")
    
    # Metadata
    word_count_total: int = Field(..., description="Total words across all 6 formats")
    generated_at: datetime = Field(default_factory=datetime.now, description="Generation timestamp")
    brand_voice_validated: bool = Field(default=False, description="Passed brand voice validation")
    humanized: bool = Field(default=False, description="Humanized (AI patterns removed)")


# ============================================================================
# WEEKLY CONTENT (7 DAYS)
# ============================================================================
class WeeklyContent(BaseModel):
    """Complete weekly content output (7 days × 6 formats)."""
    week_number: int = Field(..., description="Week number (1-52)")
    year: int = Field(..., description="Year (YYYY)")
    start_date: str = Field(..., description="Week start date (YYYY-MM-DD)")
    end_date: str = Field(..., description="Week end date (YYYY-MM-DD)")
    
    # 7 days of content
    monday: DayContent = Field(..., description="Monday content (6 formats)")
    tuesday: DayContent = Field(..., description="Tuesday content (6 formats)")
    wednesday: DayContent = Field(..., description="Wednesday content (6 formats)")
    thursday: DayContent = Field(..., description="Thursday content (6 formats)")
    friday: DayContent = Field(..., description="Friday content (6 formats)")
    saturday: DayContent = Field(..., description="Saturday content (6 formats)")
    sunday: DayContent = Field(..., description="Sunday content (6 formats)")
    
    # Metadata
    total_formats: int = Field(default=42, description="Total content pieces (7 days × 6 formats)")
    total_words: int = Field(..., description="Total words for entire week")
    pipeline_completed_at: datetime = Field(default_factory=datetime.now, description="Pipeline completion time")
    all_humanized: bool = Field(default=False, description="All content humanized")
    quality_issues: List[str] = Field(default=[], description="Any quality flags or issues")
    
    def get_day_by_name(self, day_name: str) -> DayContent:
        """Retrieve day content by name."""
        days = {
            "monday": self.monday,
            "tuesday": self.tuesday,
            "wednesday": self.wednesday,
            "thursday": self.thursday,
            "friday": self.friday,
            "saturday": self.saturday,
            "sunday": self.sunday,
        }
        return days.get(day_name.lower())
    
    def to_markdown_export(self) -> dict:
        """Convert to markdown export format (7 .md files)."""
        exports = {}
        days_list = [
            ("01-mon", self.monday),
            ("02-tue", self.tuesday),
            ("03-wed", self.wednesday),
            ("04-thu", self.thursday),
            ("05-fri", self.friday),
            ("06-sat", self.saturday),
            ("07-sun", self.sunday),
        ]
        
        for day_prefix, day_content in days_list:
            filename = f"{day_prefix}-{day_content.content_type.lower().replace(' ', '-')}.md"
            exports[filename] = self._format_day_markdown(day_content)
        
        return exports
    
    @staticmethod
    def _format_day_markdown(day: DayContent) -> str:
        """Format a single day as markdown."""
        md = f"# {day.day.capitalize()} - {day.topic}\n\n"
        md += f"**Date:** {day.date}\n"
        md += f"**Type:** {day.content_type}\n"
        md += f"**Source:** {day.source}\n\n"
        
        md += "## Format 1: Talking Head\n"
        md += f"{day.talking_head.script}\n\n"
        md += f"*Duration: {day.talking_head.duration_seconds}s | Production: {day.talking_head.production_notes}*\n\n"
        
        md += "## Format 2: B-Roll + Caption\n"
        md += f"**Hook:** {day.broll_caption.visual_hook}\n"
        md += f"{day.broll_caption.caption_text}\n\n"
        
        md += "## Format 3: Long Text Clip\n"
        md += f"**{day.long_text_clip.headline}**\n\n"
        md += f"{day.long_text_clip.body_text}\n\n"
        
        md += "## Format 4: Carousel\n"
        for slide in day.carousel.slides:
            md += f"**Slide {slide.slide_number}:** {slide.headline}\n"
            md += f"{slide.body_text}\n\n"
        
        md += "## Format 5: Stat Card\n"
        md += f"**{day.stat_card.primary_stat}** - {day.stat_card.context_line}\n"
        md += f"{day.stat_card.explanation}\n\n"
        
        md += "## Format 6: Poll Story\n"
        md += f"**{day.poll_story.poll_question}**\n"
        md += f"- {day.poll_story.option_a}\n"
        md += f"- {day.poll_story.option_b}\n\n"
        
        return md


# ============================================================================
# AGENT RESPONSES
# ============================================================================
class SourceData(BaseModel):
    """Structured output from Source & Research Agent."""
    papers: List[dict] = Field(default=[], description="Research papers fetched")
    news_items: List[dict] = Field(default=[], description="News items fetched")
    abc_topic: Optional[str] = Field(default=None, description="ABC of AI topic for the week")
    fetch_timestamp: datetime = Field(default_factory=datetime.now)


class PipelineStatus(BaseModel):
    """Status tracking for pipeline execution."""
    stage: str = Field(..., description="Current pipeline stage")
    completed_steps: List[str] = Field(default=[], description="Completed steps")
    current_day: Optional[str] = Field(default=None, description="Current day being processed")
    errors: List[str] = Field(default=[], description="Any errors encountered")
    status: str = Field(..., description="Status (running, completed, failed)")
    progress_percent: int = Field(default=0, description="Progress percentage 0-100")
