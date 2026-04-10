#!/usr/bin/env python3
"""
Render a Mermaid diagram and insert it into diagram_frame.pptx.

Usage:
    python scripts/render_diagram.py research/workflow.mmd [out/diagram.pptx]

Pipeline:
    1. Render .mmd → .png via Mermaid CLI (npx)
    2. Insert PNG into diagram_frame.pptx placeholder
    3. Save to output path

Fallback if npx fails: mermaid.ink web API
"""

import base64
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches


TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "diagram_frame.pptx"


def render_mermaid_npx(mmd_path: str, png_path: str) -> bool:
    """Render via npx @mermaid-js/mermaid-cli."""
    try:
        result = subprocess.run(
            ["npx", "-y", "-p", "@mermaid-js/mermaid-cli", "mmdc",
             "-i", mmd_path, "-o", png_path,
             "-t", "neutral", "-w", "2000", "--scale", "2"],
            capture_output=True, text=True, timeout=60
        )
        if result.returncode == 0 and Path(png_path).exists():
            print("  ✓ Rendered via Mermaid CLI (npx)")
            return True
        else:
            print(f"  ⚠ Mermaid CLI failed: {result.stderr[:200]}")
            return False
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        print(f"  ⚠ Mermaid CLI unavailable: {e}")
        return False


def render_mermaid_ink(mmd_path: str, png_path: str) -> bool:
    """Fallback: render via mermaid.ink web API."""
    try:
        mmd_text = Path(mmd_path).read_text()
        encoded = base64.urlsafe_b64encode(mmd_text.encode()).decode()
        url = f"https://mermaid.ink/img/{encoded}"

        print(f"  Fetching from mermaid.ink...")
        urllib.request.urlretrieve(url, png_path)

        if Path(png_path).exists() and Path(png_path).stat().st_size > 100:
            print("  ✓ Rendered via mermaid.ink fallback")
            return True
        else:
            print("  ⚠ mermaid.ink returned empty/invalid image")
            return False
    except Exception as e:
        print(f"  ⚠ mermaid.ink failed: {e}")
        return False


def insert_into_frame(png_path: str, output_path: str, title: str = None):
    """Insert rendered PNG into diagram_frame.pptx."""
    prs = Presentation(str(TEMPLATE))
    slide = prs.slides[0]

    # Update title if provided
    if title:
        for shape in slide.shapes:
            if shape.name == "header_title":
                shape.text_frame.paragraphs[0].text = title
                break

    # Remove the placeholder textbox and add the image
    placeholder = None
    for shape in slide.shapes:
        if shape.name == "diagram_image":
            placeholder = shape
            break

    if placeholder:
        # Get placeholder position and size
        left = placeholder.left
        top = placeholder.top
        width = placeholder.width
        height = placeholder.height

        # Remove placeholder
        sp = placeholder._element
        sp.getparent().remove(sp)

        # Add image in same position
        slide.shapes.add_picture(png_path, left, top, width, height)
    else:
        # Fallback: center the image
        slide.shapes.add_picture(
            png_path,
            Inches(0.8), Inches(1.5), Inches(11.5), Inches(5.5)
        )

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    prs.save(output_path)
    print(f"  ✓ Diagram PPTX: {output_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python render_diagram.py <input.mmd> [output.pptx] [--title 'Diagram Title']")
        sys.exit(1)

    mmd_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) >= 3 and not sys.argv[2].startswith("--") else "out/diagram.pptx"

    title = None
    if "--title" in sys.argv:
        title_idx = sys.argv.index("--title") + 1
        if title_idx < len(sys.argv):
            title = sys.argv[title_idx]

    if not Path(mmd_path).exists():
        print(f"Error: {mmd_path} not found")
        sys.exit(1)

    # Render to PNG
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        png_path = tmp.name

    success = render_mermaid_npx(mmd_path, png_path)
    if not success:
        success = render_mermaid_ink(mmd_path, png_path)
    if not success:
        print("  ✗ All rendering methods failed.")
        print("  Manual fallback: paste diagram at https://mermaid.live and screenshot")
        sys.exit(1)

    # Insert into PPTX
    insert_into_frame(png_path, output_path, title)

    # Cleanup
    Path(png_path).unlink(missing_ok=True)


if __name__ == "__main__":
    main()
