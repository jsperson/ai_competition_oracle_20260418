# Prompt 05b — Visual Generation

**When:** After slide copy is finalized (minute 85-95)
**Time budget:** 10 minutes (prompt generation instant, Scott generates images externally)
**Input:** `research/synthesis.md` + slide copy from `05_slides.md`
**Output:** 1-2 JPEG images saved to `out/visuals/`

---

## Why Visuals Matter

A single strong image on the title slide or solution slide elevates the entire deck from "AI-generated" to "polished pitch." Judges notice. But more than 2 images is diminishing returns on a 5-hour timeline — don't overdo it.

---

## How It Works

1. **Claude generates tailored image prompts** based on the product, industry, and color palette
2. **Scott generates images externally** (Gemini, ChatGPT, Midjourney — whatever's available)
3. **Scott saves JPEGs to `out/visuals/`** with descriptive names
4. **Claude inserts them into the deck** via python-pptx or Scott drags them in manually

---

## Which Slides Get Visuals

Pick **1-2** from this priority list:

| Priority | Slide | Visual Type | Why |
|----------|-------|-------------|-----|
| 1 | Title (Slide 1) | Hero illustration or photo | First impression — sets the tone for everything |
| 2 | Solution (Slide 3) | App mockup or product visual | Makes the product feel real, not hypothetical |
| 3 | Problem (Slide 2) | Emotional photo | Only if the problem is visual (e.g., pollution, crowding) |
| — | Other slides | Skip | Data slides (market, financials) work better with native charts |

**Default:** Generate prompts for title hero + solution mockup unless the challenge suggests otherwise.

---

## Prompt Generation Template

When generating prompts for Scott, follow this structure:

### Title Slide Hero Image

```
Aspect ratio: 16:9
Style: [Match industry vibe — warm illustration for consumer, clean/minimal for B2B, bold for marketplace]
```

**Prompt formula:**
> A [style] of [subject relevant to product]. [Color palette from theme.json or deck colors] color palette with [accent color] accents. [Mood/feel] — suitable as a pitch deck hero image with space on the [left/right] side for text overlay. No text in the image.

**Example (pet care):**
> A warm, stylized illustration of a happy golden retriever sitting next to its smiling owner on a sunlit front porch. Modern flat illustration style with soft gradients, navy blue (#1A3C5E) and teal (#2E86AB) color palette with orange (#F18F01) accents. Clean, minimal background with subtle geometric shapes. Friendly, trustworthy, premium feel — suitable as a pitch deck hero image with space on the left side for text overlay. No text in the image.

### Solution Slide — App Mockup

```
Aspect ratio: 9:16 (portrait phone) or 16:9 (landscape with phone)
Style: Photorealistic phone, illustrated/clean UI
```

**Prompt formula:**
> A clean, modern smartphone mockup showing a [product type] app interface. The screen displays [key UI element relevant to the product's core action]. [Primary color] header bar with [secondary color] accent elements. Minimal UI design with generous whitespace, rounded corners, sans-serif typography. Floating phone with subtle shadow on white background. No real brand names or logos.

**Example (pet care):**
> A clean, modern smartphone mockup showing a pet care booking app interface. The screen displays a provider card with a 4.8 star rating, provider photo, "Book Now" button in orange (#F18F01), and a pet profile thumbnail. Navy blue (#1A3C5E) header bar with teal (#2E86AB) accent elements. Minimal UI design with generous whitespace, rounded corners, sans-serif typography. Floating phone with subtle shadow on white background. No real brand names or logos.

---

## Industry-Specific Style Guide

| Industry | Hero Style | Mood | Color Tendency |
|----------|-----------|------|----------------|
| Consumer/Lifestyle | Warm illustration, soft gradients | Friendly, approachable | Warm tones, orange/coral accents |
| B2B/Enterprise | Clean photo or minimal illustration | Professional, trustworthy | Navy, blue, gray |
| Healthcare/Wellness | Calm photo or gentle illustration | Caring, reliable | Green, teal, white |
| Food/Agriculture | Rich photography or earthy illustration | Fresh, natural | Green, earth tones |
| Fintech | Abstract geometric or clean minimal | Sophisticated, secure | Dark blue, purple, gold |
| Education | Bright, diverse illustration | Energetic, inclusive | Primary colors, warm |
| Sustainability | Nature photography or eco illustration | Hopeful, grounded | Green, earth, sky blue |

---

## Insertion Methods

### Method 1: Claude inserts via python-pptx (preferred)

After Scott saves images to `out/visuals/`, Claude runs:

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
slide.shapes._spTree.insert(2, shape._element)  # Behind text elements

# Solution slide — centered product mockup
slide = prs.slides[2]
img_width = Inches(3.5)
img_height = Inches(6)
left = (prs.slide_width - img_width) // 2
top = Inches(1.5)
slide.shapes.add_picture("out/visuals/mockup.jpg", left, top, img_width, img_height)

prs.save("out/deck.pptx")
```

### Method 2: Manual in PowerPoint

Scott drags images into slides and positions them manually. Faster for one-off adjustments.

### Method 3: Claude in PowerPoint

Include in the polish prompt: "Insert the hero image on slide 1 as a background" — but this requires the image to already be in the deck or accessible.

---

## File Naming Convention

```
out/visuals/
├── hero.jpg          # Title slide background/hero
├── mockup.jpg        # App/product mockup
└── [other].jpg       # Any additional visuals
```

Always JPEG. Keep filenames simple and descriptive.

---

## Quality Checklist

- [ ] Images match the deck's color palette (or at least don't clash)
- [ ] No text baked into the images (text goes on top via PowerPoint)
- [ ] Resolution is high enough for presentation (at least 1920x1080 for hero)
- [ ] Hero image has clear space for text overlay
- [ ] Mockup looks plausible (not uncanny valley UI)
- [ ] Total visual count: 1-2, not more

---

## Competition Day Flow

```
Claude: "Here are your image prompts. Generate these and save as JPEGs to out/visuals/"
  ↓
Scott: Generates images in Gemini/ChatGPT (2-3 min)
  ↓
Scott: Saves to out/visuals/hero.jpg and out/visuals/mockup.jpg
  ↓
Claude: Inserts into deck via python-pptx
  ↓
Continue to review & polish (prompt 08)
```
