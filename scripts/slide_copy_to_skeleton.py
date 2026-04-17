#!/usr/bin/env python3
"""
Build a skeleton .pptx from prompt 05's slide_copy.yaml + a professional template.

Bridges the schema gap between slide_copy.yaml (headline/subhead/visual/content)
and fill_presentation.py (template + placeholder indices). Translates in-memory
and invokes fill_presentation's logic directly — no intermediate file.

Usage:
    slide_copy_to_skeleton.py <slide_copy.yaml> <template.pptx> [output.pptx]

Example:
    slide_copy_to_skeleton.py out/slide_copy.yaml \\
        templates/professional/elegant_blue_green.pptx \\
        out/deck_skeleton.pptx
"""

import sys
import tempfile
from pathlib import Path

import yaml
from pptx import Presentation

from fill_presentation import fill_presentation


# Map slide_copy.yaml layout names to an ordered list of candidate
# layout names that might exist in professional templates. The first
# candidate found in the template wins; if none match, we pass the
# original name through and let fill_presentation's partial-matcher
# handle it (falling back to layout 0 on total miss).
LAYOUT_CANDIDATES = {
    "title slide": ["TITLE", "Title Slide", "TITLE_SLIDE"],
    "title and content": [
        "TITLE_AND_BODY",
        "Title and Content",
        "OBJECT",
        "ONE_COLUMN_TEXT",
        "TITLE_AND_CONTENT",
    ],
    "section header": ["SECTION_HEADER", "Section Header"],
    "two content": ["TITLE_AND_TWO_COLUMNS", "TWO_OBJECTS", "Two Content"],
    "blank": ["BLANK", "Blank"],
}


def pick_layout(name: str, template_layouts: set) -> str:
    """Return the best-matching layout name present in the template."""
    candidates = LAYOUT_CANDIDATES.get(name.lower().strip(), [name])
    normalized = {n.lower(): n for n in template_layouts}
    for candidate in candidates:
        hit = normalized.get(candidate.lower())
        if hit:
            return hit
    return candidates[0]  # caller (fill_presentation) will log a warning


def translate_slide(slide: dict, template_layouts: set) -> dict:
    """Map a slide_copy.yaml slide to fill_presentation's placeholder format."""
    layout = pick_layout(slide.get("layout", "Title and Content"), template_layouts)
    headline = slide.get("headline", "").strip()
    subhead = slide.get("subhead")
    content = slide.get("content")

    placeholders = {0: headline}

    if subhead and not content:
        placeholders[1] = subhead.strip()
    elif content:
        placeholders[1] = content.rstrip()

    return {"layout": layout, "placeholders": placeholders}


def build_fill_spec(slide_copy_path: Path, template_path: Path) -> dict:
    with slide_copy_path.open() as f:
        data = yaml.safe_load(f)

    slides_in = data.get("slides", [])
    if not slides_in:
        raise SystemExit(f"No slides found in {slide_copy_path}")

    prs = Presentation(str(template_path))
    template_layouts = {layout.name for layout in prs.slide_layouts}

    return {
        "template": str(template_path),
        "slides": [translate_slide(s, template_layouts) for s in slides_in],
    }


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        return 1

    slide_copy = Path(sys.argv[1])
    template = Path(sys.argv[2])
    output = Path(sys.argv[3]) if len(sys.argv) > 3 else Path("out/deck_skeleton.pptx")

    for path in (slide_copy, template):
        if not path.exists():
            print(f"Error: {path} does not exist", file=sys.stderr)
            return 1

    spec = build_fill_spec(slide_copy, template)

    # fill_presentation reads content from a YAML file, so round-trip via tmpfile.
    with tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False) as tmp:
        yaml.safe_dump(spec, tmp)
        tmp_path = tmp.name

    try:
        fill_presentation(str(template), tmp_path, str(output))
    finally:
        Path(tmp_path).unlink(missing_ok=True)

    return 0


if __name__ == "__main__":
    sys.exit(main())
