#!/usr/bin/env python3
"""
Fill a professional PPTX template using standard slide layouts.

Works with ANY well-built PowerPoint template — uses standard placeholder
indices (0=title, 1=content/left, 2=right) instead of custom named placeholders.

Content YAML format:
    template: templates/professional/clean_modern.pptx
    slides:
      - layout: "Title Slide"
        placeholders:
          0: "PawPath"
          1: "Trusted pet care, one tap away"
      - layout: "Title and Content"
        placeholders:
          0: "Pet Owners Deserve Better"
          1: |
            • 86.9M US households own pets
            • 42% delay travel due to unreliable care
      - layout: "Two Content"
        placeholders:
          0: "Problem & Solution"
          1: |
            • Problem bullet 1
            • Problem bullet 2
          2: |
            • Solution bullet 1
            • Solution bullet 2
      - layout: "Blank"
        image: "out/workflow.png"
        image_title: "Operational Workflow"

Usage:
    python scripts/fill_presentation.py <template.pptx> <content.yaml> [output.pptx]
"""

import sys
import yaml
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu


def find_layout(prs, layout_name):
    """Find a slide layout by name (case-insensitive partial match)."""
    target = layout_name.lower().strip()
    # Exact match first
    for layout in prs.slide_layouts:
        if layout.name.lower().strip() == target:
            return layout
    # Partial match
    for layout in prs.slide_layouts:
        if target in layout.name.lower():
            return layout
    return None


def fill_placeholder(slide, idx, text):
    """Fill a placeholder by index with text content."""
    try:
        ph = slide.placeholders[idx]
    except KeyError:
        print(f"  ⚠ Placeholder index {idx} not found on slide")
        return False

    # Clear existing text
    tf = ph.text_frame
    tf.clear()

    # Split into lines and add as paragraphs
    lines = text.strip().split("\n")
    for i, line in enumerate(lines):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        # Strip bullet markers for clean text
        clean = line.strip()
        if clean.startswith(("• ", "- ", "· ")):
            clean = clean[2:]

        p.text = clean

        # Copy font from the first paragraph's first run if available
        # (preserves the template's font styling)

    return True


def add_image_slide(prs, slide, image_path, title=None):
    """Add an image to a blank or title-only slide."""
    from pptx.util import Inches

    # Add image centered on slide
    slide_width = prs.slide_width
    slide_height = prs.slide_height

    # Leave room for title if present
    top_offset = Inches(1.5) if title else Inches(0.5)
    available_height = slide_height - top_offset - Inches(0.5)
    available_width = slide_width - Inches(1)

    # Add the image
    img_path = Path(image_path)
    if img_path.exists():
        left = Inches(0.5)
        slide.shapes.add_picture(
            str(img_path), left, top_offset,
            width=available_width, height=available_height
        )
        print(f"  ✓ Added image: {img_path.name}")
    else:
        print(f"  ⚠ Image not found: {image_path}")


def fill_presentation(template_path, content_path, output_path):
    """Fill a professional template with content."""
    # Load content
    with open(content_path) as f:
        content = yaml.safe_load(f)

    # Load template
    prs = Presentation(template_path)

    # Delete all existing slides (keep layouts). The r:id attribute lives
    # in the relationships namespace — a plain .get("r:id") doesn't resolve
    # the prefix, so use the fully-qualified name.
    from pptx.oxml.ns import qn
    while len(prs.slides) > 0:
        sldId = prs.slides._sldIdLst[0]
        rId = sldId.get(qn("r:id"))
        if rId:
            prs.part.drop_rel(rId)
        prs.slides._sldIdLst.remove(sldId)

    print(f"  Template: {Path(template_path).name}")
    print(f"  Cleared existing slides, {len(prs.slide_layouts)} layouts available")

    # Build slides from content
    slides_content = content.get("slides", [])
    for i, slide_spec in enumerate(slides_content):
        layout_name = slide_spec.get("layout", "Title and Content")
        layout = find_layout(prs, layout_name)

        if layout is None:
            print(f"  ⚠ Layout \"{layout_name}\" not found, using first layout")
            layout = prs.slide_layouts[0]

        slide = prs.slides.add_slide(layout)
        print(f"  Slide {i+1}: layout \"{layout.name}\"", end="")

        # Fill placeholders
        placeholders = slide_spec.get("placeholders", {})
        filled = 0
        for idx, text in placeholders.items():
            idx = int(idx)
            if fill_placeholder(slide, idx, str(text)):
                filled += 1
        print(f" — {filled} placeholder(s) filled")

        # Add image if specified
        image_path = slide_spec.get("image")
        if image_path:
            image_title = slide_spec.get("image_title")
            add_image_slide(prs, slide, image_path, image_title)

    # Save
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    prs.save(output_path)
    print(f"\n  ✓ Saved: {output_path} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python scripts/fill_presentation.py <template.pptx> <content.yaml> [output.pptx]")
        sys.exit(1)

    template = sys.argv[1]
    content = sys.argv[2]
    output = sys.argv[3] if len(sys.argv) >= 4 else "out/presentation.pptx"

    fill_presentation(template, content, output)
