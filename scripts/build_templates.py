#!/usr/bin/env python3
"""
Build all Oracle track PPTX templates programmatically.

Templates use marker colors (ugly, deliberate) so swap_theme.py can
find-and-replace them with real brand colors at competition time.

Marker colors:
  Primary   #FF00FF  (magenta)
  Secondary #00FFFF  (cyan)
  Accent    #FFFF00  (yellow)
  Text      #111111  (near-black)
  Background #FFFFFF (white)
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from copy import deepcopy

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"

# Marker colors
PRIMARY = RGBColor(0xFF, 0x00, 0xFF)    # magenta
SECONDARY = RGBColor(0x00, 0xFF, 0xFF)  # cyan
ACCENT = RGBColor(0xFF, 0xFF, 0x00)     # yellow
TEXT = RGBColor(0x11, 0x11, 0x11)       # near-black
TEXT_LIGHT = RGBColor(0xFF, 0xFF, 0xFF) # white (for text on dark bg)
BG = RGBColor(0xFF, 0xFF, 0xFF)        # white

# Slide dimensions (16:9)
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

FONT_FAMILY = "Inter"


def new_prs():
    """Create a blank 16:9 presentation."""
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs


def add_rect(slide, left, top, width, height, fill_color, name=None):
    """Add a filled rectangle shape."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()  # no border
    if name:
        shape.name = name
    return shape


def add_textbox(slide, left, top, width, height, text, font_size=18,
                bold=False, color=TEXT, align=PP_ALIGN.LEFT, name=None,
                font_family=FONT_FAMILY, anchor=MSO_ANCHOR.TOP):
    """Add a text box with single-run formatting."""
    txbox = slide.shapes.add_textbox(left, top, width, height)
    txbox.text_frame.word_wrap = True
    txbox.text_frame.auto_size = None

    p = txbox.text_frame.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_family
    p.alignment = align

    txbox.text_frame.paragraphs[0].space_before = Pt(0)
    txbox.text_frame.paragraphs[0].space_after = Pt(0)

    if name:
        txbox.name = name
    return txbox


def add_placeholder_label(slide, left, top, width, height, label, name):
    """Add a labeled placeholder box with dashed-style border."""
    txbox = slide.shapes.add_textbox(left, top, width, height)
    txbox.text_frame.word_wrap = True
    tf = txbox.text_frame
    p = tf.paragraphs[0]
    p.text = f"[{label}]"
    p.font.size = Pt(14)
    p.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
    p.font.name = FONT_FAMILY
    p.alignment = PP_ALIGN.CENTER

    # Light border to show placeholder area
    txbox.line.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)
    txbox.line.width = Pt(1)
    txbox.name = name
    return txbox


def add_header_band(slide, text, top=Inches(0)):
    """Add a full-width primary-color header band with white title."""
    band_h = Inches(1.2)
    add_rect(slide, Inches(0), top, SLIDE_W, band_h, PRIMARY, name="header_band")
    add_textbox(
        slide, Inches(0.8), top + Inches(0.2), Inches(11), Inches(0.8),
        text, font_size=36, bold=True, color=TEXT_LIGHT,
        name="header_title"
    )
    return band_h


def add_slide_number(slide, num, total=None):
    """Add slide number in bottom-right."""
    label = f"{num}" if not total else f"{num}/{total}"
    add_textbox(
        slide, SLIDE_W - Inches(1.2), SLIDE_H - Inches(0.5),
        Inches(1), Inches(0.4), label,
        font_size=10, color=RGBColor(0x99, 0x99, 0x99),
        align=PP_ALIGN.RIGHT, name="slide_number"
    )


# ─────────────────────────────────────────────────────────────────────
# DECK: 5-slide investor pitch
# ─────────────────────────────────────────────────────────────────────

def build_deck_5slide():
    prs = new_prs()

    # --- Slide 1: Title ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    # Primary color block left side
    add_rect(slide, Inches(0), Inches(0), Inches(4.5), SLIDE_H, PRIMARY,
             name="title_color_block")
    # Product name
    add_textbox(
        slide, Inches(5.2), Inches(2.0), Inches(7.5), Inches(1.5),
        "PRODUCT NAME", font_size=48, bold=True, color=TEXT,
        name="title_product_name"
    )
    # Tagline
    add_textbox(
        slide, Inches(5.2), Inches(3.6), Inches(7.5), Inches(1.0),
        "Your tagline goes here", font_size=24, color=TEXT,
        name="title_tagline"
    )
    # Accent stripe
    add_rect(slide, Inches(5.2), Inches(3.3), Inches(3), Inches(0.06),
             ACCENT, name="title_accent_line")

    # --- Slide 2: Problem / Solution ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_band(slide, "Problem & Solution")
    add_slide_number(slide, 2, 5)

    # Two-column layout
    col_w = Inches(5.8)
    col_top = Inches(1.6)
    col_h = Inches(5.2)

    # Problem column
    add_rect(slide, Inches(0.5), col_top, col_w, Inches(0.06), SECONDARY,
             name="problem_divider")
    add_textbox(
        slide, Inches(0.5), col_top + Inches(0.2), col_w, Inches(0.5),
        "THE PROBLEM", font_size=16, bold=True, color=SECONDARY,
        name="problem_label"
    )
    add_placeholder_label(
        slide, Inches(0.5), col_top + Inches(0.8), col_w, col_h - Inches(1),
        "Problem bullets", "problem_bullets"
    )

    # Solution column
    add_rect(slide, Inches(7.0), col_top, col_w, Inches(0.06), PRIMARY,
             name="solution_divider")
    add_textbox(
        slide, Inches(7.0), col_top + Inches(0.2), col_w, Inches(0.5),
        "THE SOLUTION", font_size=16, bold=True, color=PRIMARY,
        name="solution_label"
    )
    add_placeholder_label(
        slide, Inches(7.0), col_top + Inches(0.8), col_w, col_h - Inches(1),
        "Solution bullets", "solution_bullets"
    )

    # --- Slide 3: Market & Differentiation ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_band(slide, "Market & Differentiation")
    add_slide_number(slide, 3, 5)

    # Market section (top half)
    add_textbox(
        slide, Inches(0.8), Inches(1.6), Inches(5), Inches(0.5),
        "MARKET SIZE", font_size=16, bold=True, color=SECONDARY,
        name="market_label"
    )
    add_placeholder_label(
        slide, Inches(0.8), Inches(2.2), Inches(11.5), Inches(2.2),
        "TAM / SAM / SOM or market sizing bullets", "market_content"
    )

    # Divider
    add_rect(slide, Inches(0.8), Inches(4.6), Inches(11.5), Inches(0.04),
             ACCENT, name="market_diff_divider")

    # Differentiation section (bottom half)
    add_textbox(
        slide, Inches(0.8), Inches(4.8), Inches(5), Inches(0.5),
        "COMPETITIVE DIFFERENTIATION", font_size=16, bold=True,
        color=SECONDARY, name="diff_label"
    )
    add_placeholder_label(
        slide, Inches(0.8), Inches(5.4), Inches(11.5), Inches(1.5),
        "3-4 differentiation bullets", "diff_content"
    )

    # --- Slide 4: 3-Year P&L ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_band(slide, "3-Year Financial Projection")
    add_slide_number(slide, 4, 5)

    # Build actual table: Y1Q1-Q4 + Y2 + Y3 = 6 cols + label col
    rows, cols = 5, 7  # Revenue, COGS, Gross Margin, OpEx, EBITDA x 7 cols
    tbl_left = Inches(0.8)
    tbl_top = Inches(1.8)
    tbl_w = Inches(11.5)
    tbl_h = Inches(4.5)

    table_shape = slide.shapes.add_table(rows + 1, cols, tbl_left, tbl_top, tbl_w, tbl_h)
    table_shape.name = "pnl_table"
    table = table_shape.table

    # Header row
    headers = ["", "Y1 Q1", "Y1 Q2", "Y1 Q3", "Y1 Q4", "Year 2", "Year 3"]
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = h
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(12)
            p.font.bold = True
            p.font.color.rgb = TEXT_LIGHT
            p.font.name = FONT_FAMILY
            p.alignment = PP_ALIGN.CENTER
        cell.fill.solid()
        cell.fill.fore_color.rgb = PRIMARY

    # Row labels
    row_labels = ["Revenue", "COGS", "Gross Margin", "OpEx", "EBITDA"]
    for i, label in enumerate(row_labels):
        cell = table.cell(i + 1, 0)
        cell.text = label
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(12)
            p.font.bold = True
            p.font.color.rgb = TEXT
            p.font.name = FONT_FAMILY
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(0xF5, 0xF5, 0xF5)

    # Data cells — placeholder text
    for r in range(1, rows + 1):
        for c in range(1, cols):
            cell = table.cell(r, c)
            cell.text = "$0"
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(12)
                p.font.color.rgb = TEXT
                p.font.name = FONT_FAMILY
                p.alignment = PP_ALIGN.RIGHT
            cell.fill.solid()
            cell.fill.fore_color.rgb = BG

    # --- Slide 5: Funding Ask ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_band(slide, "The Ask")
    add_slide_number(slide, 5, 5)

    # Big number
    add_textbox(
        slide, Inches(0.8), Inches(1.8), Inches(11.5), Inches(1.5),
        "$X.XM", font_size=72, bold=True, color=PRIMARY,
        align=PP_ALIGN.CENTER, name="funding_ask_number"
    )

    # Accent underline
    add_rect(slide, Inches(4), Inches(3.2), Inches(5.3), Inches(0.06),
             ACCENT, name="ask_accent_line")

    # Use of funds
    add_textbox(
        slide, Inches(0.8), Inches(3.6), Inches(5.5), Inches(0.4),
        "USE OF FUNDS", font_size=16, bold=True, color=SECONDARY,
        name="funding_uof_label"
    )
    add_placeholder_label(
        slide, Inches(0.8), Inches(4.1), Inches(5.5), Inches(2.5),
        "3-4 use-of-funds bullets", "funding_use_of_funds"
    )

    # Runway + team credibility
    add_textbox(
        slide, Inches(7.0), Inches(3.6), Inches(5.5), Inches(0.4),
        "RUNWAY & TEAM", font_size=16, bold=True, color=SECONDARY,
        name="funding_runway_label"
    )
    add_placeholder_label(
        slide, Inches(7.0), Inches(4.1), Inches(5.5), Inches(2.5),
        "18-month runway statement + team credibility",
        "funding_runway_team"
    )

    out = TEMPLATES_DIR / "deck_5slide.pptx"
    prs.save(str(out))
    print(f"  ✓ {out.name}")
    return out


# ─────────────────────────────────────────────────────────────────────
# DECK: 10-slide Sequoia-style
# ─────────────────────────────────────────────────────────────────────

def build_deck_10slide():
    prs = new_prs()

    slides_spec = [
        ("PRODUCT NAME", None, "title"),            # 1
        ("The Problem", "problem_content", None),    # 2
        ("The Solution", "solution_content", None),  # 3
        ("Why Now", "why_now_content", None),         # 4
        ("Market Size", "market_content", None),      # 5
        ("Competition", "competition_content", None), # 6
        ("Product", "product_content", None),         # 7
        ("Business Model", "business_model_content", None),  # 8
        ("Team", "team_content", None),               # 9
        ("The Ask", "ask_content", None),             # 10
    ]

    for i, (title, content_name, slide_type) in enumerate(slides_spec):
        slide = prs.slides.add_slide(prs.slide_layouts[6])

        if slide_type == "title":
            # Title slide — same layout as 5-slide
            add_rect(slide, Inches(0), Inches(0), Inches(4.5), SLIDE_H,
                     PRIMARY, name="title_color_block")
            add_textbox(
                slide, Inches(5.2), Inches(2.0), Inches(7.5), Inches(1.5),
                title, font_size=48, bold=True, color=TEXT,
                name="title_product_name"
            )
            add_textbox(
                slide, Inches(5.2), Inches(3.6), Inches(7.5), Inches(1.0),
                "Your tagline goes here", font_size=24, color=TEXT,
                name="title_tagline"
            )
            add_rect(slide, Inches(5.2), Inches(3.3), Inches(3), Inches(0.06),
                     ACCENT, name="title_accent_line")
        else:
            add_header_band(slide, title)
            add_slide_number(slide, i + 1, 10)
            add_placeholder_label(
                slide, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.2),
                f"{title} content", content_name
            )

    out = TEMPLATES_DIR / "deck_10slide.pptx"
    prs.save(str(out))
    print(f"  ✓ {out.name}")
    return out


# ─────────────────────────────────────────────────────────────────────
# DECK: Flex (title + 1 content + closing)
# ─────────────────────────────────────────────────────────────────────

def build_deck_flex():
    prs = new_prs()

    # Title
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, Inches(0), Inches(0), Inches(4.5), SLIDE_H, PRIMARY,
             name="title_color_block")
    add_textbox(
        slide, Inches(5.2), Inches(2.0), Inches(7.5), Inches(1.5),
        "PRODUCT NAME", font_size=48, bold=True, color=TEXT,
        name="title_product_name"
    )
    add_textbox(
        slide, Inches(5.2), Inches(3.6), Inches(7.5), Inches(1.0),
        "Your tagline goes here", font_size=24, color=TEXT,
        name="title_tagline"
    )
    add_rect(slide, Inches(5.2), Inches(3.3), Inches(3), Inches(0.06),
             ACCENT, name="title_accent_line")

    # Content slide (duplicate this as needed)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_band(slide, "Section Title")
    add_placeholder_label(
        slide, Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.2),
        "Content — duplicate this slide as needed", "content_area"
    )

    # Closing / CTA
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_rect(slide, Inches(0), Inches(0), SLIDE_W, SLIDE_H, PRIMARY,
             name="closing_bg")
    add_textbox(
        slide, Inches(1), Inches(2.5), Inches(11), Inches(1.5),
        "CALL TO ACTION", font_size=48, bold=True, color=TEXT_LIGHT,
        align=PP_ALIGN.CENTER, name="closing_cta"
    )
    add_textbox(
        slide, Inches(1), Inches(4.2), Inches(11), Inches(1.0),
        "Contact / next steps", font_size=24, color=TEXT_LIGHT,
        align=PP_ALIGN.CENTER, name="closing_contact"
    )

    out = TEMPLATES_DIR / "deck_flex.pptx"
    prs.save(str(out))
    print(f"  ✓ {out.name}")
    return out


# ─────────────────────────────────────────────────────────────────────
# ONE-PAGER: Landscape executive summary
# ─────────────────────────────────────────────────────────────────────

def build_onepager():
    prs = new_prs()
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Header band
    band_h = Inches(0.9)
    add_rect(slide, Inches(0), Inches(0), SLIDE_W, band_h, PRIMARY,
             name="onepager_header_band")
    add_textbox(
        slide, Inches(0.5), Inches(0.15), Inches(8), Inches(0.6),
        "PRODUCT NAME — Executive Summary", font_size=28, bold=True,
        color=TEXT_LIGHT, name="onepager_title"
    )

    # Left column (~60%) — narrative
    left_top = Inches(1.2)
    left_w = Inches(7.5)

    sections = [
        ("PROBLEM", "onepager_problem", Inches(1.5)),
        ("SOLUTION", "onepager_solution", Inches(1.5)),
        ("WHY NOW", "onepager_why_now", Inches(1.2)),
    ]
    y = left_top
    for label, name, height in sections:
        add_textbox(
            slide, Inches(0.5), y, left_w, Inches(0.4),
            label, font_size=12, bold=True, color=SECONDARY, name=f"{name}_label"
        )
        add_placeholder_label(
            slide, Inches(0.5), y + Inches(0.4), left_w, height - Inches(0.5),
            f"{label.title()} narrative", name
        )
        y += height

    # Right column (~40%) — P&L mini-table + ask
    right_left = Inches(8.3)
    right_w = Inches(4.5)

    add_textbox(
        slide, right_left, left_top, right_w, Inches(0.4),
        "3-YEAR PROJECTION", font_size=12, bold=True, color=SECONDARY,
        name="onepager_pnl_label"
    )
    add_placeholder_label(
        slide, right_left, left_top + Inches(0.4), right_w, Inches(2.0),
        "Mini P&L table", "onepager_pnl"
    )

    add_rect(slide, right_left, left_top + Inches(2.6), right_w, Inches(0.04),
             ACCENT, name="onepager_divider")

    add_textbox(
        slide, right_left, left_top + Inches(2.8), right_w, Inches(0.8),
        "$X.XM ASK", font_size=36, bold=True, color=PRIMARY,
        align=PP_ALIGN.CENTER, name="onepager_ask_number"
    )

    add_placeholder_label(
        slide, right_left, left_top + Inches(3.7), right_w, Inches(1.5),
        "Use of funds + runway", "onepager_ask_detail"
    )

    # Footer — citations
    add_rect(slide, Inches(0), SLIDE_H - Inches(0.5), SLIDE_W, Inches(0.5),
             RGBColor(0xF5, 0xF5, 0xF5), name="onepager_footer_bg")
    add_textbox(
        slide, Inches(0.5), SLIDE_H - Inches(0.45), Inches(12), Inches(0.35),
        "Sources: [citations]", font_size=8, color=RGBColor(0x99, 0x99, 0x99),
        name="onepager_citations"
    )

    out = TEMPLATES_DIR / "onepager.pptx"
    prs.save(str(out))
    print(f"  ✓ {out.name}")
    return out


# ─────────────────────────────────────────────────────────────────────
# DIAGRAM FRAME: Header + picture placeholder
# ─────────────────────────────────────────────────────────────────────

def build_diagram_frame():
    prs = new_prs()
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Header band
    add_header_band(slide, "Operational Workflow")

    # Large picture placeholder area
    img_left = Inches(0.8)
    img_top = Inches(1.5)
    img_w = Inches(11.5)
    img_h = Inches(5.5)

    add_placeholder_label(
        slide, img_left, img_top, img_w, img_h,
        "Diagram image — rendered externally, inserted here",
        "diagram_image"
    )

    out = TEMPLATES_DIR / "diagram_frame.pptx"
    prs.save(str(out))
    print(f"  ✓ {out.name}")
    return out


# ─────────────────────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
    print("Building templates...")
    build_deck_5slide()
    build_deck_10slide()
    build_deck_flex()
    build_onepager()
    build_diagram_frame()
    print("Done. Templates in:", TEMPLATES_DIR)
