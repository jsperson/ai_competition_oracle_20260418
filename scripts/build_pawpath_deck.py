#!/usr/bin/env python3
"""
Build the PawPath pitch deck applying slide design best practices.
No bullet lists. Visual patterns only.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Slide dimensions: widescreen 16:9
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# Color palette — warm/friendly for pet care (coral + navy + teal)
PRIMARY = RGBColor(0x1A, 0x3C, 0x5E)     # Deep navy
SECONDARY = RGBColor(0x2E, 0x86, 0xAB)   # Teal
ACCENT = RGBColor(0xF1, 0x8F, 0x01)      # Warm orange
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_BG = RGBColor(0xF5, 0xF5, 0xF0)    # Warm off-white
DARK_TEXT = RGBColor(0x1B, 0x1B, 0x1B)
LIGHT_TEXT = RGBColor(0x99, 0x99, 0x99)   # Source citations
CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)      # White cards on light bg


def set_font(run, size_pt, color=DARK_TEXT, bold=False, font_name="Helvetica Neue"):
    """Set font properties on a run."""
    run.font.size = Pt(size_pt)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = font_name


def add_text_box(slide, left, top, width, height, text, size_pt,
                 color=DARK_TEXT, bold=False, alignment=PP_ALIGN.LEFT,
                 anchor=MSO_ANCHOR.TOP):
    """Add a text box with styled text."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    p = tf.paragraphs[0]
    p.alignment = alignment
    run = p.add_run()
    run.text = text
    set_font(run, size_pt, color, bold)
    return txBox


def add_rect(slide, left, top, width, height, fill_color, line_color=None):
    """Add a filled rectangle."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
    else:
        shape.line.fill.background()
    return shape


def add_rounded_rect(slide, left, top, width, height, fill_color):
    """Add a rounded rectangle (card)."""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    return shape


def build_slide_1_title(prs):
    """Slide 1: Title — Product name large, tagline, clean background."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank

    # Full-slide navy background
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, PRIMARY)

    # Accent line
    line_w = Inches(2)
    add_rect(slide, Inches(1), Inches(3.2), line_w, Inches(0.06), ACCENT)

    # Product name — massive
    add_text_box(slide, Inches(1), Inches(1.5), Inches(11), Inches(1.8),
                 "PawPath", 72, WHITE, bold=True)

    # Tagline
    add_text_box(slide, Inches(1), Inches(3.5), Inches(8), Inches(1),
                 "Trusted pet care, one tap away", 32, RGBColor(0xBB, 0xCC, 0xDD))


def build_slide_2_problem(prs):
    """Slide 2: Problem — Single devastating statistic as full-slide statement."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Light background
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, LIGHT_BG)

    # Headline (small, top)
    add_text_box(slide, Inches(1), Inches(0.8), Inches(11), Inches(0.6),
                 "THE PROBLEM", 14, SECONDARY, bold=True)

    # Big stat — centered, dominant
    stat_text = "42%"
    add_text_box(slide, Inches(1), Inches(1.8), Inches(11.333), Inches(2),
                 stat_text, 120, PRIMARY, bold=True, alignment=PP_ALIGN.CENTER)

    # Context line
    add_text_box(slide, Inches(2), Inches(3.8), Inches(9.333), Inches(1.2),
                 "of pet owners delay travel or decline\nsocial plans because they can't find\ntrustwor"
                 "thy care for their pets.", 32, DARK_TEXT, alignment=PP_ALIGN.CENTER)

    # Source citation
    add_text_box(slide, Inches(2), Inches(5.8), Inches(9.333), Inches(0.5),
                 "— APPA Consumer Survey, 2024", 16, LIGHT_TEXT, alignment=PP_ALIGN.CENTER)

    # Supporting stats as small callouts at bottom
    stats = [
        ("86.9M", "pet-owning\nhouseholds"),
        ("$30.3B", "US pet care\nservices market"),
        ("23M", "pets adopted\nduring COVID"),
    ]
    card_w = Inches(3.2)
    card_h = Inches(1.1)
    start_x = Inches(1.2)
    y = Inches(6.0)
    gap = Inches(0.4)

    for i, (number, label) in enumerate(stats):
        x = start_x + i * (card_w + gap)
        # Number
        add_text_box(slide, x, y, card_w, Inches(0.5),
                     number, 24, ACCENT, bold=True, alignment=PP_ALIGN.CENTER)
        # Label
        add_text_box(slide, x, y + Inches(0.45), card_w, Inches(0.6),
                     label, 12, LIGHT_TEXT, alignment=PP_ALIGN.CENTER)


def build_slide_3_solution(prs):
    """Slide 3: Solution — 2x3 icon grid showing capabilities."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # White background
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, WHITE)

    # Header band
    add_rect(slide, 0, 0, SLIDE_W, Inches(1.4), PRIMARY)
    add_text_box(slide, Inches(1), Inches(0.35), Inches(11), Inches(0.8),
                 "Complete Pet Care, One App", 36, WHITE, bold=True)

    # 2x3 icon grid — each cell is a card
    capabilities = [
        ("🔍", "Smart Match", "AI pairs pet temperament\nto provider specialty"),
        ("🏥", "Vet Telehealth", "Instant licensed vet consult\nwhen concerns arise"),
        ("📱", "One-Tap Booking", "Browse, book, and pay\nin under 60 seconds"),
        ("✅", "Vetted Providers", "Background check + first aid\ncert + in-person assessment"),
        ("📊", "Live Care Reports", "GPS tracking, photos,\nand notes every session"),
        ("⭐", "Quality Guaranteed", "4.0 minimum rating\nor provider is retrained"),
    ]

    cols = 3
    card_w = Inches(3.4)
    card_h = Inches(2.3)
    start_x = Inches(0.9)
    start_y = Inches(1.9)
    gap_x = Inches(0.5)
    gap_y = Inches(0.4)

    for i, (icon, title, desc) in enumerate(capabilities):
        row = i // cols
        col = i % cols
        x = start_x + col * (card_w + gap_x)
        y = start_y + row * (card_h + gap_y)

        # Card background
        add_rounded_rect(slide, x, y, card_w, card_h, LIGHT_BG)

        # Icon (large)
        add_text_box(slide, x + Inches(0.3), y + Inches(0.2), Inches(1), Inches(0.7),
                     icon, 36, DARK_TEXT)

        # Title
        add_text_box(slide, x + Inches(0.3), y + Inches(0.9), card_w - Inches(0.6), Inches(0.5),
                     title, 20, PRIMARY, bold=True)

        # Description
        add_text_box(slide, x + Inches(0.3), y + Inches(1.4), card_w - Inches(0.6), Inches(0.8),
                     desc, 14, DARK_TEXT)


def build_slide_4_market(prs):
    """Slide 4: Market — 3 big metric callout cards."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, WHITE)

    # Header band
    add_rect(slide, 0, 0, SLIDE_W, Inches(1.4), PRIMARY)
    add_text_box(slide, Inches(1), Inches(0.35), Inches(11), Inches(0.8),
                 "$30B Market, Fragmented and Ripe", 36, WHITE, bold=True)

    # Three metric cards
    metrics = [
        ("$30.3B", "TAM", "US pet care\nservices market", "IBISWorld, 2025"),
        ("$8.2B", "SAM", "Sitting, walking, grooming\nin metros 100K+", "IBISWorld, 2025"),
        ("$12M", "SOM by Y3", "Kansas + adjacent\nmetro markets", "Bottom-up model"),
    ]

    card_w = Inches(3.4)
    card_h = Inches(3.8)
    start_x = Inches(1.2)
    y = Inches(2.0)
    gap = Inches(0.5)

    for i, (number, label, desc, source) in enumerate(metrics):
        x = start_x + i * (card_w + gap)

        # Card
        card = add_rounded_rect(slide, x, y, card_w, card_h, LIGHT_BG)

        # Label (small, top of card)
        add_text_box(slide, x + Inches(0.3), y + Inches(0.3), card_w - Inches(0.6), Inches(0.4),
                     label, 14, SECONDARY, bold=True)

        # Big number
        add_text_box(slide, x + Inches(0.3), y + Inches(0.7), card_w - Inches(0.6), Inches(1.2),
                     number, 54, PRIMARY, bold=True)

        # Description
        add_text_box(slide, x + Inches(0.3), y + Inches(2.0), card_w - Inches(0.6), Inches(0.8),
                     desc, 16, DARK_TEXT)

        # Source
        add_text_box(slide, x + Inches(0.3), y + Inches(3.0), card_w - Inches(0.6), Inches(0.4),
                     source, 11, LIGHT_TEXT)

    # Growth callout at bottom
    add_text_box(slide, Inches(1.2), Inches(6.2), Inches(10), Inches(0.5),
                 "Pet services growing 6.2% CAGR  ·  Vet telehealth growing 19.4% CAGR",
                 14, SECONDARY, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(1.2), Inches(6.6), Inches(10), Inches(0.4),
                 "Sources: IBISWorld 2025, Mordor Intelligence 2025",
                 11, LIGHT_TEXT, alignment=PP_ALIGN.CENTER)


def build_slide_5_how_it_works(prs):
    """Slide 5: How it works — 4-step numbered horizontal flow."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, WHITE)

    # Header band
    add_rect(slide, 0, 0, SLIDE_W, Inches(1.4), PRIMARY)
    add_text_box(slide, Inches(1), Inches(0.35), Inches(11), Inches(0.8),
                 "How PawPath Works", 36, WHITE, bold=True)

    # 4 steps as cards with connecting arrows
    steps = [
        ("①", "Profile\nYour Pet", "Temperament, health\nneeds, preferences"),
        ("②", "AI Matches\nTop Providers", "Specialty, availability,\nproximity, ratings"),
        ("③", "Book\n& Pay", "Select provider,\nconfirm in one tap"),
        ("④", "Care Report\n& Vet Alert", "Photos, GPS, notes —\nvet consult if flagged"),
    ]

    card_w = Inches(2.6)
    card_h = Inches(3.5)
    start_x = Inches(0.7)
    y = Inches(2.2)
    gap = Inches(0.5)
    arrow_w = Inches(0.3)

    for i, (num, title, desc) in enumerate(steps):
        x = start_x + i * (card_w + gap + arrow_w)

        # Card
        add_rounded_rect(slide, x, y, card_w, card_h, LIGHT_BG)

        # Step number (large, colored)
        add_text_box(slide, x, y + Inches(0.2), card_w, Inches(0.8),
                     num, 42, ACCENT, bold=True, alignment=PP_ALIGN.CENTER)

        # Step title
        add_text_box(slide, x + Inches(0.2), y + Inches(1.1), card_w - Inches(0.4), Inches(1.0),
                     title, 22, PRIMARY, bold=True, alignment=PP_ALIGN.CENTER)

        # Step description
        add_text_box(slide, x + Inches(0.2), y + Inches(2.2), card_w - Inches(0.4), Inches(1.0),
                     desc, 14, DARK_TEXT, alignment=PP_ALIGN.CENTER)

        # Arrow between cards (except after last)
        if i < len(steps) - 1:
            arrow_x = x + card_w + Inches(0.1)
            add_text_box(slide, arrow_x, y + Inches(1.3), Inches(0.5), Inches(0.6),
                         "→", 36, SECONDARY, bold=True, alignment=PP_ALIGN.CENTER)

    # Bottom note
    add_text_box(slide, Inches(1), Inches(6.2), Inches(11), Inches(0.5),
                 "Quality score below 4.0 triggers provider review and retraining",
                 14, LIGHT_TEXT, alignment=PP_ALIGN.CENTER)


def build_slide_6_financials(prs):
    """Slide 6: Financials — Key trajectory numbers, not a table."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, WHITE)

    # Header band
    add_rect(slide, 0, 0, SLIDE_W, Inches(1.4), PRIMARY)
    add_text_box(slide, Inches(1), Inches(0.35), Inches(11), Inches(0.8),
                 "Path to $2.5M Revenue by Year 3", 36, WHITE, bold=True)

    # Three year cards showing trajectory
    years = [
        ("Year 1", "$965K", "GMV", "$180K", "Revenue", "($238K)", "EBITDA", "73%", "Gross Margin"),
        ("Year 2", "$4.2M", "GMV", "$780K", "Revenue", "($15K)", "EBITDA", "78%", "Gross Margin"),
        ("Year 3", "$14M", "GMV", "$2.5M", "Revenue", "$625K", "EBITDA", "81%", "Gross Margin"),
    ]

    card_w = Inches(3.4)
    card_h = Inches(4.2)
    start_x = Inches(1.2)
    y = Inches(1.8)
    gap = Inches(0.5)

    for i, (year, gmv, gmv_l, rev, rev_l, ebitda, ebitda_l, gm, gm_l) in enumerate(years):
        x = start_x + i * (card_w + gap)

        # Card - highlight Year 3
        bg = LIGHT_BG if i < 2 else PRIMARY
        text_color = DARK_TEXT if i < 2 else WHITE
        num_color = PRIMARY if i < 2 else ACCENT
        label_color = LIGHT_TEXT if i < 2 else RGBColor(0xBB, 0xCC, 0xDD)

        card = add_rounded_rect(slide, x, y, card_w, card_h, bg)

        # Year label
        add_text_box(slide, x + Inches(0.3), y + Inches(0.2), card_w - Inches(0.6), Inches(0.4),
                     year, 16, label_color, bold=True)

        # GMV
        add_text_box(slide, x + Inches(0.3), y + Inches(0.7), card_w - Inches(0.6), Inches(0.5),
                     gmv, 36, num_color, bold=True)
        add_text_box(slide, x + Inches(0.3), y + Inches(1.2), card_w - Inches(0.6), Inches(0.3),
                     gmv_l, 12, label_color)

        # Revenue
        add_text_box(slide, x + Inches(0.3), y + Inches(1.6), card_w - Inches(0.6), Inches(0.5),
                     rev, 28, num_color, bold=True)
        add_text_box(slide, x + Inches(0.3), y + Inches(2.05), card_w - Inches(0.6), Inches(0.3),
                     rev_l, 12, label_color)

        # EBITDA
        add_text_box(slide, x + Inches(0.3), y + Inches(2.5), card_w - Inches(0.6), Inches(0.5),
                     ebitda, 22, num_color, bold=True)
        add_text_box(slide, x + Inches(0.3), y + Inches(2.9), card_w - Inches(0.6), Inches(0.3),
                     ebitda_l, 12, label_color)

        # Gross Margin
        add_text_box(slide, x + Inches(0.3), y + Inches(3.4), card_w - Inches(0.6), Inches(0.5),
                     gm, 22, num_color, bold=True)
        add_text_box(slide, x + Inches(0.3), y + Inches(3.7), card_w - Inches(0.6), Inches(0.3),
                     gm_l, 12, label_color)

    # Breakeven callout
    add_text_box(slide, Inches(1.2), Inches(6.4), Inches(10), Inches(0.5),
                 "Breakeven mid-Year 2  ·  15% take rate  ·  Wichita → KC → OKC → 3 more metros",
                 14, SECONDARY, bold=True, alignment=PP_ALIGN.CENTER)


def build_slide_7_ask(prs):
    """Slide 7: The Ask — Big number + use of funds bar + milestones."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Navy background for closing impact
    add_rect(slide, 0, 0, SLIDE_W, SLIDE_H, PRIMARY)

    # Big number
    add_text_box(slide, Inches(1), Inches(0.8), Inches(11.333), Inches(1.5),
                 "$750K", 96, ACCENT, bold=True, alignment=PP_ALIGN.CENTER)

    add_text_box(slide, Inches(1), Inches(2.2), Inches(11.333), Inches(0.5),
                 "Seed Round  ·  18-Month Runway", 24, RGBColor(0xBB, 0xCC, 0xDD),
                 alignment=PP_ALIGN.CENTER)

    # Use of funds as horizontal bars
    funds = [
        ("Engineering & Product", 0.50, "Platform, AI matching, vet telehealth"),
        ("Sales & Marketing", 0.25, "Provider onboarding, owner acquisition"),
        ("Operations", 0.15, "Background checks, certification, support"),
        ("G&A & Reserve", 0.10, ""),
    ]

    bar_start_x = Inches(2)
    bar_max_w = Inches(7)
    bar_h = Inches(0.45)
    y_start = Inches(3.2)
    bar_gap = Inches(0.7)

    for i, (label, pct, desc) in enumerate(funds):
        y = y_start + i * bar_gap

        # Label + percentage
        add_text_box(slide, Inches(2), y - Inches(0.25), Inches(5), Inches(0.3),
                     f"{int(pct*100)}%  {label}", 14, WHITE, bold=True)

        # Bar background
        add_rounded_rect(slide, bar_start_x, y, bar_max_w, bar_h,
                         RGBColor(0x2A, 0x4C, 0x6E))

        # Bar fill
        if pct > 0.08:  # Don't render tiny bars
            add_rounded_rect(slide, bar_start_x, y, Inches(7 * pct / 0.5), bar_h, ACCENT)

    # Milestones
    milestones = [
        ("500", "Vetted\nProviders"),
        ("5,000", "Active\nOwners"),
        ("$4M+", "Annualized\nGMV"),
        ("3", "Metro\nMarkets"),
    ]

    card_w = Inches(2.4)
    start_x = Inches(1.5)
    y = Inches(6.0)
    gap = Inches(0.5)

    for i, (num, label) in enumerate(milestones):
        x = start_x + i * (card_w + gap)
        add_text_box(slide, x, y, card_w, Inches(0.5),
                     num, 28, ACCENT, bold=True, alignment=PP_ALIGN.CENTER)
        add_text_box(slide, x, y + Inches(0.45), card_w, Inches(0.5),
                     label, 12, RGBColor(0xBB, 0xCC, 0xDD), alignment=PP_ALIGN.CENTER)


def main():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    build_slide_1_title(prs)
    build_slide_2_problem(prs)
    build_slide_3_solution(prs)
    build_slide_4_market(prs)
    build_slide_5_how_it_works(prs)
    build_slide_6_financials(prs)
    build_slide_7_ask(prs)

    output = "out/pawpath_deck.pptx"
    prs.save(output)
    print(f"✓ Built {output} — {len(prs.slides)} slides")
    print("\nSlide lineup:")
    print("  1. Title — PawPath (navy bg, large type)")
    print("  2. Problem — 42% stat as full-slide statement")
    print("  3. Solution — 2×3 icon grid with capability cards")
    print("  4. Market — 3 metric callout cards (TAM/SAM/SOM)")
    print("  5. How It Works — 4-step numbered flow with cards")
    print("  6. Financials — 3 year trajectory cards (Y3 highlighted)")
    print("  7. The Ask — $750K big number + fund bars + milestone callouts")


if __name__ == "__main__":
    main()
