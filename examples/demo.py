# SPDX-License-Identifier: MIT
"""Generate visual packs for the two fictional example briefs.

Run from the repository root:

    PYTHONPATH=src python examples/demo.py

Output goes to examples/output/ (git-ignored). Brands and products in the
example briefs are fictional.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fcommerce_visual_kit import build_visual_pack, render_captions_md, render_prompts_md  # noqa: E402

EXAMPLES = Path(__file__).resolve().parent


def main() -> int:
    for brief_name in ("brief_saree.json", "brief_earbuds.json"):
        brief = json.loads((EXAMPLES / brief_name).read_text(encoding="utf-8"))
        pack = build_visual_pack(brief)
        outdir = EXAMPLES / "output" / brief_name.removesuffix(".json")
        outdir.mkdir(parents=True, exist_ok=True)
        (outdir / "visual_pack.json").write_text(
            json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        (outdir / "prompts.md").write_text(render_prompts_md(pack), encoding="utf-8")
        (outdir / "captions.md").write_text(render_captions_md(pack), encoding="utf-8")
        (outdir / "poster.svg").write_text(pack["poster_svg"], encoding="utf-8")
        print(
            f"{pack['product']}: {len(pack['image_prompts'])} image shots, "
            f"{len(pack['video_storyboard'])} storyboard scenes "
            f"({pack['storyboard_total_duration_s']}s), "
            f"{len(pack['captions']['hashtags'])} hashtags -> {outdir}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
