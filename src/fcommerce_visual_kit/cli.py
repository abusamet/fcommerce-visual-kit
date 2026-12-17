# SPDX-License-Identifier: MIT
"""Command-line interface for fcommerce-visual-kit."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Sequence

from .brief import CATEGORIES
from .pack import __version__, build_visual_pack, render_captions_md, render_prompts_md


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser (kept separate for testing)."""
    parser = argparse.ArgumentParser(
        prog="fcommerce-visual-kit",
        description=(
            "Turn a product brief into an AI visual pack: image prompts, "
            "a reel storyboard, Bangla/Banglish/English captions, and an "
            "SVG poster. Offline and deterministic; no API keys."
        ),
    )
    parser.add_argument("--brief", metavar="FILE", help="JSON product brief file")
    parser.add_argument(
        "--out",
        metavar="DIR",
        default="visual-pack-output",
        help="output directory (default: visual-pack-output)",
    )
    parser.add_argument("--product", help="product name (quick mode)")
    parser.add_argument("--category", choices=CATEGORIES, help="product category")
    parser.add_argument("--features", help="comma-separated key features")
    parser.add_argument("--colours", "--colors", dest="colours", help="comma-separated colours")
    parser.add_argument("--brand", help="brand / page name")
    parser.add_argument("--audience", help="target audience")
    parser.add_argument("--offer", help="offer text (only if you really run this offer)")
    parser.add_argument("--price", help="price text (only if you want it shown)")
    parser.add_argument("--language", help="language preference: bn, banglish, en, bn-en, all")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def _load_brief(args: argparse.Namespace) -> dict[str, Any]:
    brief: dict[str, Any] = {}
    if args.brief:
        path = Path(args.brief)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise ValueError(f"cannot read brief file {path}: {exc.strerror or exc}") from exc
        try:
            loaded = json.loads(text)
        except json.JSONDecodeError as exc:
            raise ValueError(f"brief file {path} is not valid JSON: {exc}") from exc
        if not isinstance(loaded, dict):
            raise ValueError(f"brief file {path} must contain a JSON object")
        brief.update(loaded)
    overrides = {
        "product_name": args.product,
        "category": args.category,
        "features": args.features,
        "colours": args.colours,
        "brand_name": args.brand,
        "target_audience": args.audience,
        "offer_text": args.offer,
        "price": args.price,
        "language": args.language,
    }
    for key, value in overrides.items():
        if value:
            brief[key] = value
    if not brief.get("product_name") and not brief.get("product"):
        raise ValueError("no product given: use --brief brief.json or --product \"Name\"")
    return brief


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI. Returns 0 on success, 2 on usage/input errors."""
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        brief = _load_brief(args)
        pack = build_visual_pack(brief)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    outdir = Path(args.out)
    try:
        outdir.mkdir(parents=True, exist_ok=True)
        (outdir / "visual_pack.json").write_text(
            json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        (outdir / "prompts.md").write_text(render_prompts_md(pack), encoding="utf-8")
        (outdir / "captions.md").write_text(render_captions_md(pack), encoding="utf-8")
        (outdir / "poster.svg").write_text(pack["poster_svg"], encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot write output to {outdir}: {exc}", file=sys.stderr)
        return 2

    print(f"Visual pack for {pack['product']} ({pack['category']}) written to {outdir}/")
    print(f"  image prompts: {len(pack['image_prompts'])} shots")
    print(
        f"  storyboard: {len(pack['video_storyboard'])} scenes, "
        f"{pack['storyboard_total_duration_s']}s reel"
    )
    print("  captions: Bangla, Banglish, English + hashtags")
    print("  files: visual_pack.json, prompts.md, captions.md, poster.svg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
