---
name: script-writer
description: >
  Use this skill to generate individual short-form video scripts for bunnybethinking.
  Triggers on: "write a script for [topic]", "generate [format] script", or when
  called by the content-pipeline skill during weekly generation. Always load the
  bunnybethinking-voice skill before generating any script. Produces scripts for
  6 formats: Talking Head, 5sec Broll, Long-text Clip, Carousel Slides, Stat Card and Poll Story.
---

# Script Writer Skill

Generates 75–110 word short-form video scripts for bunnybethinking across 4 production
formats. Every script must pass the bunnybethinking-voice rules before output.

---

## Pre-Generation Checklist

Before writing any script, confirm:
- [ ] Topic is clear (from source-fetcher or user-provided)
- [ ] All Formats are covered in single output file
  - [ ] Talking Head / B-Roll Voice Over / Green Screen
  - [ ] 5 sec B-Roll with Visual Hook and Long Caption
  - [ ] Long Text on Small 5 sec Clip 
  - [ ] Carousel Slides Content
  - [ ] Single Image with Quick Information (Stat Card)
  - [ ] Story - Poll
- [ ] Understand content format - Authoritative / Story Telling
- [ ] Content type is known (ABCs of AI (Authoritative) / News (Storytelling) / Tool Testing (Authoritative) / Mythbusting (Authoritative) / Research Paper (Authoritative))
- [ ] Funnel stage is assigned (TOFU / MOFU / BOFU)
- [ ] bunnybethinking-voice rules are loaded

## Hook Selection (Do This First)

Before writing any script:
1. Read `hooks` skill.
2. Filter hooks by the current content type (News / Jargon / Take / Tool / Paper / Observation)
3. Pick the hook that best matches the topic's emotional angle
4. Adapt minimally — swap a noun or tighten phrasing only if needed
5. Lock the hook, then write the rest of the script around it

If no hook fits the content type, pick the closest match from any category and adapt.
Never generate a hook from scratch when the bank exists.
---

## Format 1 — Talking Head / B-Roll Voice Over / Green Screen

**Purpose:** The content is spoken directly to the user, with a person showing the face.
**Funnel:** Primarily MOFU. Sometimes TOFU for strong opinion pieces.

**Content Format - Authoritative (7 sections, strict order):**
1. Hook — 1 sentence, provocative, no context yet
2. Credential — why should viewer listen to me (must be literally true and specific to the topic)
3. Context + Passive Value — Explaining the hook and establishing context for the topic
4. Actual Value — Actual value with 3 side headings to reveal one after the other
5. Outro — a memorable closer that sums up the value in a punchy way
6. CTA — something like "Also I make these kind of videos all the time, so don't forget to follow" or "Share this with someone who is..."

**Content Format - Story Telling (7 sections, strict order):**
1. Hook — 1 sentence, provocative, no context yet about the problem
2. BUT and THEN loop - introduce the problem with "but", then tease the solution with "then", and repeat it till the end of story
3. CTA — something with a direct command or provocative question to the viewer, or "follow for more" or "share with a friend"

**Word budget guidance:**
- Hook: 8–12 words
- Credential: 10–15 words
- Context + Passive Value: 15–25 words
- Actual Value: 20–30 words
- Outro: 10–15 words
- BUT and THEN loop: Each "BUT" section 15–25 words, each "THEN" section 10–15 words, in loop till end of story
- CTA: 12–15 words

**Example skeleton:**
```
[One provocative claim or question.]
[[Being a Data Scientist for 7 years] or [having a Masters in AI], [opinionated statement about the topic]]
[Here's what's actually means: [explain hook].]
[These 3 points to remember/understand — [3 side headings].]
[Remember: [punchy one-liner].]
Also I make these kind of videos all the time, so don't forget to follow for more.
```

---

## Format 2 — 5 Sec B-Roll with Visual Hook and Long Caption

**Purpose:** To have a visual text hook that captures attention for 5 secs and long caption which will lead to multiple views.
**Funnel:** Primarily TOFU — reach and discovery.

**Structure:** This is NOT a voiceover script. It is a caption-farming post.
The video is a 5-second visual hook. The real content lives in the caption.

**How it works:**
- 0–4 sec: A visually interesting medium length text appears (no talking, no voiceover)
- 2 sec: Text overlay appears on screen: "read caption"
- Viewer reads the long caption below the post
- Views inflate because Instagram counts replays while they read

**Output has 3 parts — not a script:**

### Part 1 — On-Screen Text (2 lines max)
The text that appears on the video itself before "read caption".
Must be a hook strong enough to stop the scroll.
Max 8 words. Punchy. Can be a question, a bold claim, or a stat.

### Part 2 — Shot Idea
One sentence describing what Pavan should film for the 5-second clip.
Should be visually interesting but easy to execute.
Examples: close-up of laptop screen with relevant UI, hands typing,
phone showing an AI tool, Pavan's face reacting (no words), JAWA parked
with Pavan leaning on it looking at phone.

### Part 3 — Long Caption
This is the real content. Detailed, informative, easy to read.
Structure must follow the same format as the talking head script, but adapted for text.
Must end with a strong closer and a CTA to share or comment. Can be more than 110 words since it's text, but aim for 150–250 words to balance depth with readability. Use line breaks and spacing to make it easy to read on mobile.

**Word limit:** No limit on caption. Aim for 150 words.
On-screen text: max 8 words.

**Output Format:**
```
ON-SCREEN TEXT
--------------
[max 8 words]

SHOT IDEA
---------
[one sentence]

CAPTION
-------
[long caption here]
```

---

## Format 3 — Long Text on Small 5 sec Clip 

**Purpose:** To have a visual text hook that captures attention for 5 secs and small CTA caption.
**Funnel:** Primarily TOFU — reach and discovery.

**Structure:** This is NOT a voiceover script. It is a caption-farming post.
The video is a 5-second visual hook. The real content lives in the caption.

**How it works:**
- 0–5 sec: A visually interesting long length text appears (no talking, no voiceover)
- Viewer reads the long text on the screen and it will lead to multiple views.
- Views inflate because Instagram counts replays while they read

**Output has 3 parts — not a script:**

### Part 1 — On-Screen Text (5-6 lines max)
Must start with a hook strong enough to stop the scroll.
This is the real content. Detailed, informative, easy to read.
Structure must follow the same format as the talking head script, but adapted for text.

### Part 2 — Shot Idea
One sentence describing what Pavan should film for the 5-second clip.
Should be visually interesting but easy to execute.
Examples: close-up of laptop screen with relevant UI, hands typing,
phone showing an AI tool, Pavan's face reacting (no words), JAWA parked
with Pavan leaning on it looking at phone.

### Part 3 — Long Caption
Must have a strong CTA to share or comment.

**Word limit:** Aim for 150 words.
Caption: max 8 words.

**Output Format:**
```
ON-SCREEN TEXT
--------------
[long text]

SHOT IDEA
---------
[one sentence]

CAPTION
-------
[CTA caption here]
```

---

## Format 4 — Carousel Slides Content

**Purpose:** Easy to make carousel slides.
**Funnel:** TOFU — most shareable, most authentic, most savable.

**Structure:**
- Early Slides: Hook and setup. Can be more personal and casual.
- Middle Slides: The main content. Can be more detailed and informative.
- Final Slides: The closer. Should have a strong opinion and a CTA to share or comment.

**Rules:**
- Must have 5 to 7 slides. No more, no less.
- Personal opinion is mandatory — this is not neutral reporting.
- Write like Pavan is talking to one specific friend.

---

## Format 5 — Single Image with Quick Information (Stat Card)

**Purpose:** Single Image with quick, impactful information.
**Funnel:** MOFU — quick information for existing audience.

**Structure:**
1. Single Image — This is the stat card itself. It should have a visually appealing design with the key stat or information prominently displayed.
2. Should include a hook or provocative statement related to the stat to capture attention.
3. CTA — a short caption encouraging viewers to share or comment.

---

## Format 6 — Story with a Poll

**Purpose:** To create an engaging story format that includes a poll for audience interaction.
**Funnel:** BOFU — Understanding follower behavior and preferences for future posts.

**Structure:**
1. What to Poll — Choose a specific provocative question related to the topic that can be answered with a simple poll (e.g., "Do you think this tool is worth your time?" Yes/No).
2. Should include a hook or provocative question related to the concept to capture attention.

---

## Post-Generation Quality Check

After writing the script, run this checklist:

**Word count:** Count actual words. Must be 75–110. No exceptions.
**Banned phrases:** Scan for every word in the banned list. Replace if found.
**Analogy check:** Is it from the approved bank? Does it simplify, not complicate?
**Stakes check:** Are the stakes literally true, not just dramatic?
**Read aloud test:** Does it sound like a human speaking, or like text being read?
**Opener check:** Does it start with a hook or mid-thought? Not "Welcome back" or "Today we'll..."
**Closer check:** Does it end strong? Not "The future looks bright" or "Let me know your thoughts."

---

## Output Format

```
METADATA FOR FORMAT NUMBER X
--------
Format: [Talking Head / B-Roll / Drive Talk / Greenscreen]
Content Type: [News / Jargon / Take / Tool / Paper / Observation]
Funnel: [TOFU / MOFU / BOFU]
Word Count: [X words]
Est. Duration: [X–X sec at slow-medium pace]
Topic: [one line description]
Source: [where the content came from]

SCRIPT
------
[full script]

PRODUCTION NOTES
----------------
[B-roll suggestions, text overlay ideas, greenscreen figure to show, etc.]
```
