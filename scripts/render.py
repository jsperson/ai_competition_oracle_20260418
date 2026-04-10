#!/usr/bin/env python3
"""
Oracle Track — Master Render Script

Orchestrates the full deliverable pipeline:
  1. Fill deck template with content
  2. Fill one-pager with content
  3. Render Mermaid diagram
  4. Swap theme colors on all outputs

Usage:
    python scripts/render.py                    # uses defaults
    python scripts/render.py --content research/content.yaml
    python scripts/render.py --theme team/theme.json
    python scripts/render.py --deck-template templates/deck_5slide.pptx
    python scripts/render.py --skip-diagram     # skip diagram render
    python scripts/render.py --theme-only       # only swap colors on existing out/ files

All arguments are optional. Defaults assume standard repo layout.
"""

import argparse
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = REPO_ROOT / "scripts"


def run_script(script_name, args, description):
    """Run a Python script with args, print status."""
    script = SCRIPTS / script_name
    cmd = [sys.executable, str(script)] + args
    print(f"\n{'='*60}")
    print(f"  {description}")
    print(f"  → {' '.join(cmd)}")
    print(f"{'='*60}")
    result = subprocess.run(cmd, cwd=str(REPO_ROOT))
    if result.returncode != 0:
        print(f"  ⚠ {script_name} exited with code {result.returncode}")
        return False
    return True


def main():
    parser = argparse.ArgumentParser(description="Oracle Track — Master Render")
    parser.add_argument("--content", default="research/content.yaml",
                        help="YAML content file for deck/onepager fill")
    parser.add_argument("--theme", default="team/theme.json",
                        help="Theme JSON file for color swap")
    parser.add_argument("--deck-template", default="templates/deck_5slide.pptx",
                        help="Deck template to fill")
    parser.add_argument("--onepager-template", default="templates/onepager.pptx",
                        help="One-pager template to fill")
    parser.add_argument("--diagram", default="research/workflow.mmd",
                        help="Mermaid diagram source file")
    parser.add_argument("--diagram-title", default=None,
                        help="Title for diagram slide")
    parser.add_argument("--skip-diagram", action="store_true",
                        help="Skip diagram rendering")
    parser.add_argument("--skip-fill", action="store_true",
                        help="Skip content fill (use existing out/ files)")
    parser.add_argument("--theme-only", action="store_true",
                        help="Only run theme swap on existing out/ files")
    args = parser.parse_args()

    out = REPO_ROOT / "out"
    out.mkdir(exist_ok=True)

    success = True

    if args.theme_only:
        # Just swap themes on whatever's in out/
        pptx_files = list(out.glob("*.pptx"))
        if not pptx_files:
            print("No .pptx files in out/ to theme-swap.")
            return
        for pptx in pptx_files:
            ok = run_script("swap_theme.py",
                            [str(pptx), args.theme, str(pptx)],
                            f"Theme swap: {pptx.name}")
            success = success and ok
        return

    # Step 1: Fill deck
    if not args.skip_fill:
        content_path = REPO_ROOT / args.content
        if content_path.exists():
            deck_out = str(out / Path(args.deck_template).stem.replace("deck_", "deck_filled_") ) + ".pptx"
            ok = run_script("fill_deck.py",
                            [args.deck_template, str(content_path), deck_out],
                            f"Fill deck: {args.deck_template}")
            success = success and ok

            # Fill one-pager with same content
            onepager_out = str(out / "onepager_filled.pptx")
            ok = run_script("fill_deck.py",
                            [args.onepager_template, str(content_path), onepager_out],
                            f"Fill one-pager: {args.onepager_template}")
            success = success and ok
        else:
            print(f"\n⚠ Content file not found: {content_path}")
            print("  Create it or pass --skip-fill to skip content filling.")
            success = False

    # Step 2: Render diagram
    if not args.skip_diagram:
        diagram_path = REPO_ROOT / args.diagram
        if diagram_path.exists():
            diagram_args = [str(diagram_path), str(out / "diagram.pptx")]
            if args.diagram_title:
                diagram_args += ["--title", args.diagram_title]
            ok = run_script("render_diagram.py", diagram_args,
                            f"Render diagram: {args.diagram}")
            success = success and ok
        else:
            print(f"\n⚠ Diagram file not found: {diagram_path}")
            print("  Create it or pass --skip-diagram to skip.")

    # Step 3: Swap theme on all outputs
    theme_path = REPO_ROOT / args.theme
    if theme_path.exists():
        pptx_files = list(out.glob("*.pptx"))
        for pptx in pptx_files:
            ok = run_script("swap_theme.py",
                            [str(pptx), str(theme_path), str(pptx)],
                            f"Theme swap: {pptx.name}")
            success = success and ok
    else:
        print(f"\n⚠ Theme file not found: {theme_path}")
        print("  Deliverables saved with marker colors (swap later).")

    # Summary
    print(f"\n{'='*60}")
    print(f"  RENDER COMPLETE {'✓' if success else '(with warnings)'}")
    print(f"  Output: {out}/")
    for f in sorted(out.glob("*.pptx")):
        print(f"    • {f.name}")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
