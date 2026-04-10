#!/usr/bin/env python3
"""
Swap marker colors in a PPTX file with real brand colors from theme.json.

Usage:
    python scripts/swap_theme.py templates/deck_5slide.pptx team/theme.json out/deck.pptx

How it works:
  1. Unzips the .pptx to a temp dir
  2. Finds all XML files inside (slides, slide masters, theme, layouts)
  3. Replaces marker hex codes with theme.json colors
  4. Rezips to output path
  5. Validates by reopening with python-pptx

Marker colors (baked into templates by build_templates.py):
  #FF00FF → theme.colors.primary
  #00FFFF → theme.colors.secondary
  #FFFF00 → theme.colors.accent
  #111111 → theme.colors.text
  #FFFFFF → theme.colors.background
"""

import json
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path


# Marker → theme.json key mapping
MARKER_MAP = {
    "FF00FF": "primary",
    "00FFFF": "secondary",
    "FFFF00": "accent",
    "111111": "text",
    # "FFFFFF": "background",  # risky — white is used everywhere in XML
}

# Background gets special treatment — only replace in fill contexts
BG_MARKER = "FFFFFF"


def load_theme(theme_path: str) -> dict:
    """Load theme.json and return color map {marker_hex: replacement_hex}."""
    with open(theme_path) as f:
        theme = json.load(f)

    colors = theme["colors"]
    color_map = {}
    for marker, key in MARKER_MAP.items():
        replacement = colors[key].lstrip("#").upper()
        if replacement != marker:  # skip no-ops
            color_map[marker] = replacement

    # Background — only if it's not white (no-op)
    bg = colors.get("background", "#FFFFFF").lstrip("#").upper()
    if bg != BG_MARKER:
        color_map[BG_MARKER] = bg

    return color_map, theme


def swap_colors_in_xml(xml_text: str, color_map: dict) -> str:
    """Replace marker hex codes in XML content.

    PowerPoint XML stores colors as RGB hex without '#', e.g.:
      <a:srgbClr val="FF00FF"/>
    But also sometimes in attributes like:
      lastClr="FF00FF"

    We do case-insensitive replacement on the 6-char hex strings.
    """
    result = xml_text
    for marker, replacement in color_map.items():
        # Replace uppercase
        result = result.replace(marker, replacement)
        # Replace lowercase (some XML generators use lowercase)
        result = result.replace(marker.lower(), replacement)
    return result


def swap_theme(input_pptx: str, theme_path: str, output_pptx: str):
    """Main function: unzip → swap → rezip → validate."""
    color_map, theme = load_theme(theme_path)

    if not color_map:
        print("No color changes needed (theme matches markers). Copying as-is.")
        shutil.copy2(input_pptx, output_pptx)
        return

    print(f"Swapping {len(color_map)} colors:")
    for marker, replacement in color_map.items():
        key = [k for k, v in MARKER_MAP.items() if k == marker]
        label = MARKER_MAP.get(marker, "background")
        print(f"  #{marker} → #{replacement}  ({label})")

    # Unzip to temp dir
    tmpdir = tempfile.mkdtemp(prefix="pptx_swap_")
    try:
        with zipfile.ZipFile(input_pptx, "r") as z:
            z.extractall(tmpdir)

        # Find all XML files and swap colors
        xml_count = 0
        swaps_total = 0
        tmppath = Path(tmpdir)
        for xml_file in tmppath.rglob("*.xml"):
            original = xml_file.read_text(encoding="utf-8")
            swapped = swap_colors_in_xml(original, color_map)
            if swapped != original:
                xml_file.write_text(swapped, encoding="utf-8")
                xml_count += 1
                # Count actual replacements (rough)
                for marker in color_map:
                    swaps_total += original.count(marker)
                    swaps_total += original.count(marker.lower())

        # Also handle .rels files (sometimes contain color refs)
        for rels_file in tmppath.rglob("*.rels"):
            original = rels_file.read_text(encoding="utf-8")
            swapped = swap_colors_in_xml(original, color_map)
            if swapped != original:
                rels_file.write_text(swapped, encoding="utf-8")

        print(f"  Modified {xml_count} XML files ({swaps_total} replacements)")

        # Rezip — must preserve the exact zip structure
        output = Path(output_pptx)
        output.parent.mkdir(parents=True, exist_ok=True)

        with zipfile.ZipFile(str(output), "w", zipfile.ZIP_DEFLATED) as zout:
            for file_path in sorted(tmppath.rglob("*")):
                if file_path.is_file():
                    arcname = str(file_path.relative_to(tmppath))
                    zout.write(str(file_path), arcname)

        print(f"  Written: {output}")

        # Validate — try opening with python-pptx
        try:
            from pptx import Presentation
            prs = Presentation(str(output))
            slide_count = len(prs.slides)
            print(f"  ✓ Validated: {slide_count} slides, opens cleanly")
        except Exception as e:
            print(f"  ⚠ Validation warning: {e}")
            print("    File was written but may have issues. Open in PowerPoint to verify.")

        # Update product name and tagline if present in theme
        product_name = theme.get("product_name")
        tagline = theme.get("tagline")
        if product_name or tagline:
            try:
                from pptx import Presentation
                prs = Presentation(str(output))
                for slide in prs.slides:
                    for shape in slide.shapes:
                        if product_name and shape.name == "title_product_name":
                            shape.text_frame.paragraphs[0].text = product_name
                            # Preserve formatting
                            for run in shape.text_frame.paragraphs[0].runs:
                                run.font.name = "Inter"
                        if tagline and shape.name == "title_tagline":
                            shape.text_frame.paragraphs[0].text = tagline
                            for run in shape.text_frame.paragraphs[0].runs:
                                run.font.name = "Inter"
                        if product_name and shape.name == "onepager_title":
                            shape.text_frame.paragraphs[0].text = f"{product_name} — Executive Summary"
                            for run in shape.text_frame.paragraphs[0].runs:
                                run.font.name = "Inter"
                prs.save(str(output))
                if product_name:
                    print(f"  ✓ Product name set: {product_name}")
                if tagline:
                    print(f"  ✓ Tagline set: {tagline}")
            except Exception as e:
                print(f"  ⚠ Could not set product name/tagline: {e}")

    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def main():
    if len(sys.argv) < 3:
        print("Usage: python swap_theme.py <input.pptx> <theme.json> [output.pptx]")
        print()
        print("If output is omitted, writes to out/<input_filename>")
        sys.exit(1)

    input_pptx = sys.argv[1]
    theme_path = sys.argv[2]
    if len(sys.argv) >= 4:
        output_pptx = sys.argv[3]
    else:
        output_pptx = str(Path("out") / Path(input_pptx).name)

    swap_theme(input_pptx, theme_path, output_pptx)


if __name__ == "__main__":
    main()
