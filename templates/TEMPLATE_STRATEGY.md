# Template Strategy — Professional Slides for Competition Day

## What We Learned

1. **Free template sites** mostly require login/accounts — not frictionless for competition day
2. **Professional templates** with proper slide layouts (Title, Content, Two-Column) work great with python-pptx placeholder filling
3. **November's deck** was built with manual shapes on a single layout — no standard placeholders. That's how most AI/programmatic decks look (functional but ugly)
4. **The real problem** isn't finding templates — it's that our programmatic templates lack visual design

## Strategy: Pre-Download + Day-of Selection

### Before Competition (April 16-17)

Download 5-8 templates from these sources. Manual download is fine — we only do this once.

#### Source Priority

| Priority | Source | How to Get Templates | Quality |
|---|---|---|---|
| 1 | **PowerPoint built-in** | File > New > search "pitch deck" | Good, guaranteed standard layouts |
| 2 | **Slidesgo** | Create free account, download 3 .pptx | Excellent |
| 3 | **SlidesCarnival** | Browse + download (free, attribution slide) | Good |
| 4 | **Envato Elements** | $16.50/mo subscription, download a bundle | Excellent |
| 5 | **Canva** | Design in Canva, export as .pptx | Good (but layouts may not be standard) |

#### Template Variety to Cover

Download at least one of each vibe:

| Vibe | Use When | Example Industries |
|---|---|---|
| Clean/minimal | Tech, SaaS, B2B | Software, AI, data |
| Bold/colorful | Consumer, marketplace | Pet care, food delivery, fashion |
| Corporate/serious | Enterprise, government | Fintech, insurance, defense |
| Warm/organic | Health, education, community | Healthcare, nonprofit, ed-tech |
| Dark/modern | Deep tech, gaming | Cybersecurity, VR, blockchain |

### Competition Day Flow

```
1. Challenge drops → read industry + tone
2. Scott picks template from templates/professional/ that matches the vibe
3. Run: python scripts/analyze_template.py templates/professional/chosen.pptx
4. Computer generates content YAML mapped to that template's layouts
5. Run: python scripts/fill_presentation.py <template> <content.yaml> out/deck.pptx
6. Open in PowerPoint → quick manual polish if needed
7. Theme swap only if team provides brand colors
```

### Fallback: Manual in PowerPoint

If no pre-downloaded template fits:
1. Computer generates all slide copy as markdown
2. Scott opens PowerPoint → File > New → picks a template
3. Copy-paste content from Computer's output into slides
4. Takes ~10 extra minutes but guaranteed professional look

### Fallback: Our Programmatic Templates

The marker-color templates (deck_5slide, deck_10slide, deck_flex) still work as a safety net. They're ugly but the pipeline is proven end-to-end.

## Scripts

| Script | Purpose |
|---|---|
| `analyze_template.py` | Inspect any .pptx — shows layouts, placeholders, usability score |
| `fill_presentation.py` | Fill any template with standard layouts from content YAML |
| `fill_deck.py` | Fill our custom marker-color templates (legacy) |

## Pre-Flight: Template Verification

Before competition day, verify each downloaded template:
```bash
# For each template in templates/professional/
python scripts/analyze_template.py templates/professional/<name>.pptx

# Should show:
#   ✓ EXCELLENT or ✓ GOOD
#   Title slide: ✓
#   Title+Content: ✓
```

Templates that score "LIMITED" can still work — we just use manual copy-paste instead of fill_presentation.py.
