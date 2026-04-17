# Prompt 05b — Visual Generation (Nano Banana Pro)

**When:** After slide copy is finalized (during Phase 5)
**Time budget:** 5-10 minutes (generation is fast, iteration adds time)
**Input:** `research/synthesis.md` + slide copy from `05_slides.md` + `team/theme.json` (if available)
**Output:** 1-2 JPEG images saved to `out/visuals/`
**Tool:** Gemini API via Nano Banana Pro (`gemini-3-pro-image-preview`)
**Requires:** `GEMINI_API_KEY` environment variable set

---

## Why Visuals Matter

A single strong image on the title slide elevates the entire deck from "AI-generated" to "polished pitch." Judges notice. But more than 2 images is diminishing returns — don't overdo it.

---

## Which Slides Get Visuals

Pick **1-2** from this priority list:

| Priority | Slide | Visual Type | Why |
|----------|-------|-------------|-----|
| 1 | Title (Slide 1) | Hero illustration or photo | First impression — sets the tone |
| 2 | Solution (Slide 3) | App mockup or product visual | Makes the product feel real |
| 3 | Problem (Slide 2) | Emotional photo | Only if the problem is visual |
| — | Other slides | Skip | Data slides work better with charts |

**Default:** Title hero + solution mockup.

---

## Step 1: Build the Image Prompts

Read the product name, industry, and color palette from synthesis.md and theme.json. Construct prompts using these formulas:

### Title Slide Hero

**Prompt formula:**
> A [style] of [subject relevant to product]. [Brand colors] color palette with [accent] accents. [Mood] — suitable as a pitch deck hero image with space on the [left/right] for text overlay. No text in the image.

### Solution Slide Mockup

**Prompt formula:**
> A clean, modern smartphone mockup showing a [product type] app interface. The screen displays [key UI element]. [Primary color] header bar with [secondary color] accents. Minimal UI, rounded corners, sans-serif typography. Floating phone with subtle shadow on white background. No real brand names or logos.

### Industry Style Guide

| Industry | Style | Mood | Colors |
|----------|-------|------|--------|
| Consumer/Lifestyle | Warm illustration, soft gradients | Friendly, approachable | Warm tones, orange/coral |
| B2B/Enterprise | Clean photo or minimal | Professional, trustworthy | Navy, blue, gray |
| Healthcare | Calm, gentle illustration | Caring, reliable | Green, teal, white |
| Food/Agriculture | Rich photo or earthy illustration | Fresh, natural | Green, earth tones |
| Fintech | Abstract geometric | Sophisticated, secure | Dark blue, purple, gold |
| Education | Bright, diverse illustration | Energetic, inclusive | Primary colors |
| Government/Civic | Clean, authoritative | Trustworthy, efficient | Blue, gray, white |

---

## Step 2: Generate Images with Nano Banana Pro

Run this directly in Claude Code. No external tool switching.

```python
import os
from google import genai
from google.genai import types
from pathlib import Path

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# Create output directory
Path("out/visuals").mkdir(parents=True, exist_ok=True)

# --- Hero Image (16:9 for slide background) ---
hero_prompt = """[PASTE CONSTRUCTED HERO PROMPT HERE]"""

response = client.models.generate_content(
    model="gemini-3-pro-image-preview",
    contents=[hero_prompt],
    config=types.GenerateContentConfig(
        response_modalities=['TEXT', 'IMAGE'],
        image_config=types.ImageConfig(
            aspect_ratio="16:9",
            image_size="2K"
        ),
    ),
)

for part in response.parts:
    if part.inline_data:
        img = part.as_image()
        img.save("out/visuals/hero.jpg")
        print("Hero image saved to out/visuals/hero.jpg")

# --- Solution Mockup (9:16 portrait for phone, or 16:9 with phone in scene) ---
mockup_prompt = """[PASTE CONSTRUCTED MOCKUP PROMPT HERE]"""

response = client.models.generate_content(
    model="gemini-3-pro-image-preview",
    contents=[mockup_prompt],
    config=types.GenerateContentConfig(
        response_modalities=['TEXT', 'IMAGE'],
        image_config=types.ImageConfig(
            aspect_ratio="16:9",
            image_size="2K"
        ),
    ),
)

for part in response.parts:
    if part.inline_data:
        img = part.as_image()
        img.save("out/visuals/mockup.jpg")
        print("Mockup image saved to out/visuals/mockup.jpg")
```

### Iterating (If First Result Isn't Right)

Use multi-turn chat for refinement — faster than re-prompting from scratch:

```python
chat = client.chats.create(
    model="gemini-3-pro-image-preview",
    config=types.GenerateContentConfig(
        response_modalities=['TEXT', 'IMAGE'],
        image_config=types.ImageConfig(aspect_ratio="16:9", image_size="2K"),
    )
)

# First attempt
response = chat.send_message(hero_prompt)
# Save and show to Scott...

# Refine
response = chat.send_message("Make the colors warmer and add more depth to the background")
# Save refined version...
```

**Limit iterations to 2-3.** Diminishing returns after that. A good-enough image now beats a perfect image in 20 minutes.

---

## Step 3: Insert into Deck

After images are saved to `out/visuals/`:

```python
from pptx import Presentation
from pptx.util import Inches

prs = Presentation("out/deck.pptx")

# Title slide — full bleed background
slide = prs.slides[0]
slide.shapes.add_picture(
    "out/visuals/hero.jpg",
    left=0, top=0,
    width=prs.slide_width, height=prs.slide_height
)
# Move image behind text
shape = slide.shapes[-1]
slide.shapes._spTree.remove(shape._element)
slide.shapes._spTree.insert(2, shape._element)

# Solution slide — centered mockup
slide = prs.slides[2]
img_width = Inches(3.5)
img_height = Inches(6)
left = (prs.slide_width - img_width) // 2
top = Inches(1.5)
slide.shapes.add_picture("out/visuals/mockup.jpg", left, top, img_width, img_height)

prs.save("out/deck.pptx")
```

Or Scott drags them in manually in PowerPoint — sometimes faster for positioning.

---

## File Naming

```
out/visuals/
├── hero.jpg          # Title slide background
├── mockup.jpg        # App/product mockup
└── [other].jpg       # Additional visuals if needed
```

Always `.jpg` — Gemini returns JPEG format. Using `.png` extension causes media type mismatches.

---

## Quality Checklist

- [ ] Images match the deck's color palette (check against theme.json)
- [ ] No text baked into images (text goes on top via PowerPoint)
- [ ] Resolution is sufficient (2K for hero at minimum)
- [ ] Hero image has clear space for text overlay
- [ ] Mockup UI looks plausible
- [ ] Total count: 1-2 images, not more
- [ ] Files saved as `.jpg` (not `.png`)

---

## Fallback: Gemini API Unavailable

If `GEMINI_API_KEY` isn't set or the API is down:

1. **ChatGPT image gen** — paste the same prompts into ChatGPT (DALL-E)
2. **Midjourney** — if Scott has access, paste prompts with `/imagine`
3. **Skip visuals entirely** — a clean deck with no images beats a deck with a bad image. The slide copy and data are what judges score.

---

## Competition Day Flow

```
Claude: Reads synthesis.md + theme.json → constructs image prompts
  ↓
Claude: Runs Nano Banana Pro → generates images directly
  ↓
Scott: Reviews images, requests 0-2 iterations
  ↓
Claude: Inserts into deck via python-pptx
  ↓
Continue to one-pager / dashboard / meta-deliverables
```

No app switching. No copy-pasting prompts. Everything stays in Claude Code.
