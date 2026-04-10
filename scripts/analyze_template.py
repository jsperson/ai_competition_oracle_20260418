#!/usr/bin/env python3
"""
Analyze a PPTX template — report slide layouts, placeholders, and usability.

Usage:
    python scripts/analyze_template.py templates/professional/some_template.pptx
"""

import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu


def analyze(template_path):
    prs = Presentation(template_path)
    print(f"\n{'='*60}")
    print(f"  Template: {Path(template_path).name}")
    print(f"  Slide size: {prs.slide_width / 914400:.1f}\" × {prs.slide_height / 914400:.1f}\"")
    print(f"  Slide masters: {len(prs.slide_masters)}")
    print(f"  Slide layouts: {len(prs.slide_layouts)}")
    print(f"  Existing slides: {len(prs.slides)}")
    print(f"{'='*60}\n")

    # Analyze layouts
    print("SLIDE LAYOUTS:")
    print("-" * 50)
    usable_layouts = []
    for i, layout in enumerate(prs.slide_layouts):
        placeholders = []
        for ph in layout.placeholders:
            placeholders.append({
                "idx": ph.placeholder_format.idx,
                "name": ph.name,
                "type": str(ph.placeholder_format.type),
            })

        # Filter to content-relevant placeholders (skip date, footer, slide number)
        content_phs = [p for p in placeholders if p["idx"] < 10]

        print(f"\n  Layout {i}: \"{layout.name}\"")
        if content_phs:
            for p in content_phs:
                print(f"    [{p['idx']}] {p['name']} ({p['type']})")
            usable_layouts.append({"index": i, "name": layout.name, "placeholders": content_phs})
        else:
            print(f"    (no content placeholders)")

    # Analyze existing slides
    if prs.slides:
        print(f"\n\nEXISTING SLIDES:")
        print("-" * 50)
        for i, slide in enumerate(prs.slides):
            layout_name = slide.slide_layout.name if slide.slide_layout else "unknown"
            print(f"\n  Slide {i+1} (layout: \"{layout_name}\"):")
            for shape in slide.shapes:
                desc = f"    {shape.shape_type} name=\"{shape.name}\""
                if shape.has_text_frame:
                    text = shape.text_frame.text[:60].replace("\n", " ")
                    if text.strip():
                        desc += f" → \"{text}\""
                print(desc)

    # Recommendation
    print(f"\n\nRECOMMENDATION:")
    print("-" * 50)
    layout_names = {l["name"].lower() for l in usable_layouts}

    has_title = any("title slide" in n or "title" == n for n in layout_names)
    has_content = any("content" in n for n in layout_names)
    has_two_col = any("two" in n for n in layout_names)
    has_blank = any("blank" in n for n in layout_names)

    score = sum([has_title, has_content, has_two_col, has_blank])
    if score >= 3:
        print("  ✓ EXCELLENT — Has standard layouts for pitch deck use")
    elif score >= 2:
        print("  ✓ GOOD — Has enough layouts to build a deck")
    else:
        print("  ⚠ LIMITED — May need manual slide layout work")

    print(f"  Title slide: {'✓' if has_title else '✗'}")
    print(f"  Title+Content: {'✓' if has_content else '✗'}")
    print(f"  Two-column: {'✓' if has_two_col else '✗'}")
    print(f"  Blank: {'✓' if has_blank else '✗'}")

    # Print fill_presentation.py layout mapping
    print(f"\n\nSUGGESTED LAYOUT MAP (for fill_presentation.py):")
    print("-" * 50)
    for l in usable_layouts:
        content_count = len([p for p in l["placeholders"] if p["idx"] > 0])
        if content_count == 0:
            use = "title-only or blank"
        elif content_count == 1:
            use = "content slide (title + body)"
        elif content_count >= 2:
            use = "two-column or comparison"
        print(f"  \"{l['name']}\" (layout {l['index']}) → {use}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/analyze_template.py <template.pptx>")
        sys.exit(1)
    analyze(sys.argv[1])
