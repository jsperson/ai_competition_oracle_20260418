#!/usr/bin/env python3
"""
Fill a deck template with content from a YAML/Markdown content file.

Usage:
    python scripts/fill_deck.py templates/deck_5slide.pptx content.yaml out/deck.pptx

Content file format (YAML):
    product_name: "ProductName"
    tagline: "Your tagline here"
    slides:
      2:
        problem_bullets: |
          • 70,000+ job openings across Kansas [Source: KansasWorks, 2025]
          • Only 30% of adults have bachelor's degrees [Source: Census]
          • Fragmented information across 10+ websites
        solution_bullets: |
          • AI-powered career pathway matching
          • Unified program hub aggregating all training
          • Barrier navigator for transportation and childcare
      3:
        market_content: |
          • TAM: $12B US workforce development [Source: IBISWorld]
          • SAM: $800M Kansas + adjacent states
          • SOM: $15M Year 3 target (1.9% of SAM)
        diff_content: |
          • Only platform built for Kansas ecosystem
          • Direct API integrations, not link aggregation
          • Barrier-aware: addresses transportation and childcare
      4:
        pnl_table:
          - ["Revenue", "$0", "$25K", "$80K", "$200K", "$1.2M", "$4M"]
          - ["COGS", "$0", "$5K", "$12K", "$30K", "$180K", "$520K"]
          - ["Gross Margin", "0%", "80%", "85%", "85%", "85%", "87%"]
          - ["OpEx", "$120K", "$120K", "$130K", "$150K", "$800K", "$1.5M"]
          - ["EBITDA", "($120K)", "($100K)", "($62K)", "$20K", "$220K", "$1.98M"]
      5:
        funding_ask_number: "$1.5M"
        funding_use_of_funds: |
          • 50% Engineering & Product Development
          • 25% Sales & Marketing
          • 15% Operations & Partnerships
          • 10% G&A and Reserve
        funding_runway_team: |
          • 18-month runway to $1M ARR
          • Team: 20+ years data engineering, ML pipeline expertise
          • Advisory: Kansas DOL, WSU Tech, Workforce Alliance
"""

import sys
import yaml
from pathlib import Path
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor


FONT_FAMILY = "Inter"
# Use marker color for text — swap_theme.py will replace later
TEXT_COLOR = RGBColor(0x11, 0x11, 0x11)


def find_shape(slide, name):
    """Find a shape by name on a slide."""
    for shape in slide.shapes:
        if shape.name == name:
            return shape
    return None


def fill_textbox(shape, text, font_size=None, bold=None, color=None):
    """Replace text in a shape while preserving basic formatting."""
    if not shape or not hasattr(shape, "text_frame"):
        return

    tf = shape.text_frame
    # Clear existing paragraphs
    for i in range(len(tf.paragraphs) - 1, 0, -1):
        p = tf.paragraphs[i]
        p._p.getparent().remove(p._p)

    # Split text into lines and create paragraphs
    lines = text.strip().split("\n")
    for i, line in enumerate(lines):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        p.text = line.strip()
        p.font.name = FONT_FAMILY
        p.font.color.rgb = color or TEXT_COLOR
        if font_size:
            p.font.size = Pt(font_size)
        if bold is not None:
            p.font.bold = bold


def fill_table(shape, data):
    """Fill a table shape with data rows.

    data is a list of lists: [["Revenue", "$0", "$25K", ...], ...]
    First row (headers) is left untouched. Data fills rows 1+.
    """
    if not shape or not shape.has_table:
        return

    table = shape.table
    for row_idx, row_data in enumerate(data):
        table_row = row_idx + 1  # skip header row
        if table_row >= len(table.rows):
            break
        for col_idx, cell_value in enumerate(row_data):
            if col_idx >= len(table.columns):
                break
            cell = table.cell(table_row, col_idx)
            cell.text = str(cell_value)
            for p in cell.text_frame.paragraphs:
                p.font.name = FONT_FAMILY
                p.font.size = Pt(12)
                p.font.color.rgb = TEXT_COLOR


def fill_deck(template_path, content_path, output_path):
    """Main fill function."""
    with open(content_path) as f:
        content = yaml.safe_load(f)

    prs = Presentation(template_path)

    # Fill product name and tagline on all slides that have them
    product_name = content.get("product_name", "")
    tagline = content.get("tagline", "")

    for slide in prs.slides:
        if product_name:
            shape = find_shape(slide, "title_product_name")
            if shape:
                fill_textbox(shape, product_name, font_size=48, bold=True)
            shape = find_shape(slide, "onepager_title")
            if shape:
                fill_textbox(shape, f"{product_name} — Executive Summary",
                             font_size=28, bold=True,
                             color=RGBColor(0xFF, 0xFF, 0xFF))
        if tagline:
            shape = find_shape(slide, "title_tagline")
            if shape:
                fill_textbox(shape, tagline, font_size=24)

    # Fill slide-specific content
    slides_content = content.get("slides", {})
    for slide_num, slide_data in slides_content.items():
        slide_idx = int(slide_num) - 1
        if slide_idx >= len(prs.slides):
            print(f"  ⚠ Slide {slide_num} doesn't exist in template (has {len(prs.slides)} slides)")
            continue

        slide = prs.slides[slide_idx]

        if slide_data is None:
            continue

        for placeholder_name, value in slide_data.items():
            shape = find_shape(slide, placeholder_name)

            if shape is None:
                print(f"  ⚠ Placeholder '{placeholder_name}' not found on slide {slide_num}")
                continue

            if placeholder_name == "pnl_table" and isinstance(value, list):
                fill_table(shape, value)
            elif isinstance(value, str):
                fill_textbox(shape, value)
            else:
                print(f"  ⚠ Unknown value type for '{placeholder_name}': {type(value)}")

    # Save
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    prs.save(output_path)
    print(f"  ✓ Filled deck: {output_path} ({len(prs.slides)} slides)")


def main():
    if len(sys.argv) < 3:
        print("Usage: python fill_deck.py <template.pptx> <content.yaml> [output.pptx]")
        print()
        print("Content file is YAML. See docstring for format.")
        sys.exit(1)

    template = sys.argv[1]
    content = sys.argv[2]
    output = sys.argv[3] if len(sys.argv) >= 4 else str(Path("out") / Path(template).name)

    fill_deck(template, content, output)


if __name__ == "__main__":
    main()
