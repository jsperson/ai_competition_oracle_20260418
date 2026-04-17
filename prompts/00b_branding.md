# Prompt 00b — Color Palette + Logo Generation

**When:** After triage (09:30–10:00), parallel with research. Before team rally.
**Time budget:** 10 minutes
**Input:** Challenge text + triage result
**Output:** `team/theme.json` updated with real colors + logo saved to `out/visuals/logo.jpg`
**Tool:** Gemini API via Nano Banana Pro (`gemini-3-pro-image-preview`)
**Requires:** `GEMINI_API_KEY` environment variable set

---

## Why This Runs Early

The color palette and logo are derived from the **challenge domain**, not the solution. Food access? Earth tones and greens. Workforce development? Blues and professional tones. The Architect track, the Muse track, and Oracle all need consistent branding — generating it early means everyone works from the same visual identity.

---

## Step 1: Pick the Palette

Read the challenge text and triage result. Use the domain to select colors:

| Domain | Primary | Secondary | Accent | Mood |
|--------|---------|-----------|--------|------|
| Food / Agriculture | #2D6A4F | #52B788 | #F77F00 | Fresh, natural, urgent |
| Healthcare / Wellness | #168AAD | #76C893 | #F4A261 | Caring, reliable |
| Workforce / Education | #1A3C5E | #2E86AB | #F18F01 | Professional, energetic |
| Government / Civic | #1B3A4B | #4A90D9 | #E07A5F | Trustworthy, efficient |
| Technology / SaaS | #0B1D51 | #3A86FF | #FFBE0B | Modern, sharp |
| Environment / Sustainability | #1B4332 | #40916C | #FFD166 | Natural, forward-thinking |
| Finance / Economic | #212529 | #2B6CB0 | #D4A843 | Sophisticated, stable |
| Community / Social | #7B2D8E | #3AAFA9 | #FFC233 | Inclusive, vibrant |

These are starting points. Adjust based on the specific challenge tone.

**Rules:**
- Primary = dominant color (headers, nav, card accents)
- Secondary = supporting (charts, secondary buttons)
- Accent = highlight (CTAs, badges, key numbers)
- Text = always near-black (#1B1B1B) on white (#FFFFFF)
- Must pass WCAG AA contrast on white backgrounds

### Output: Update theme.json

```json
{
  "product_name": "[TBD — updated after rally]",
  "tagline": "[TBD — updated after rally]",
  "colors": {
    "primary": "#XXXXXX",
    "secondary": "#XXXXXX",
    "accent": "#XXXXXX",
    "text": "#1B1B1B",
    "background": "#FFFFFF"
  },
  "font_family": "Inter",
  "logo_path": "out/visuals/logo.jpg"
}
```

Product name and tagline stay TBD until the team rally. Colors and logo are ready now.

---

## Step 2: Generate Logo

Use Nano Banana Pro to generate a simple, clean logo mark based on the challenge domain.

**Logo prompt formula:**
> A minimal, modern logo mark for a [domain] initiative. Simple geometric shape suggesting [concept]. Uses [primary color] on white background. No text — just the symbol. Clean vector style, suitable for a pitch deck. Professional and polished.

**Examples by domain:**
- Food access: "Simple geometric shape suggesting connected pathways and fresh produce"
- Workforce: "Simple geometric shape suggesting upward movement and human potential"
- Healthcare: "Simple geometric shape suggesting care and connection"
- Civic/government: "Simple geometric shape suggesting community and structure"

```python
import os
from google import genai
from google.genai import types
from pathlib import Path

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
Path("out/visuals").mkdir(parents=True, exist_ok=True)

logo_prompt = """[CONSTRUCTED LOGO PROMPT]"""

response = client.models.generate_content(
    model="gemini-3-pro-image-preview",
    contents=[logo_prompt],
    config=types.GenerateContentConfig(
        response_modalities=['TEXT', 'IMAGE'],
        image_config=types.ImageConfig(
            aspect_ratio="1:1",
            image_size="1K"
        ),
    ),
)

for part in response.parts:
    if part.inline_data:
        img = part.as_image()
        img.save("out/visuals/logo.jpg")
        print("Logo saved to out/visuals/logo.jpg")
```

**Iterate once if needed.** Don't chase perfection — a clean, domain-appropriate mark is enough.

---

## Step 3: Share with Team

After generating:
1. `theme.json` is updated with colors — anyone on the team can reference it
2. Logo is in `out/visuals/logo.jpg` — Architect and Muse tracks can use it immediately
3. Announce at rally: "Palette and logo are ready in theme.json and out/visuals/"

---

## Fallback: Gemini API Unavailable

1. **Palette still works** — pick from the domain table above, update theme.json manually
2. **Logo** — skip it. A deck without a logo is fine. A deck with a bad logo is worse.

---

## Quality Checklist

- [ ] Colors match challenge domain/mood
- [ ] Primary passes WCAG AA contrast on white
- [ ] theme.json updated (product_name and tagline can be TBD)
- [ ] Logo is clean, simple, no text baked in
- [ ] Logo saved as .jpg, 1:1 aspect ratio
- [ ] Team notified that branding assets are ready
