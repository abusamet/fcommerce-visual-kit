# SPDX-License-Identifier: MIT
"""fcommerce-visual-kit: AI visual packs for Facebook-commerce sellers.

Turn a product brief into image-generation prompts, a reel storyboard with
video prompts, Bangla/Banglish/English captions, and an SVG poster —
deterministically, offline, with no API keys.
"""

from .brief import Brief, normalize_brief
from .pack import __version__, build_visual_pack, render_captions_md, render_prompts_md
from .poster import render_poster_svg

__all__ = [
    "Brief",
    "build_visual_pack",
    "normalize_brief",
    "render_captions_md",
    "render_poster_svg",
    "render_prompts_md",
    "__version__",
]
