# SPDX-License-Identifier: MIT
"""Navy/gold SVG poster rendering with XML-escaped seller text."""

from __future__ import annotations

import textwrap
from xml.sax.saxutils import escape

from .brief import Brief


def _wrap(text: str, width: int, max_lines: int) -> list[str]:
    """Wrap text to at most ``max_lines`` lines, ellipsising overflow."""
    lines = textwrap.wrap(text, width=width) or [""]
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(" .,") + "…"
    return lines


def render_poster_svg(brief: Brief) -> str:
    """Render a 1080x1080 navy/gold poster for ``brief`` as SVG text.

    All seller-supplied text is XML-escaped. Offer and price appear only
    when supplied in the brief. No external fonts or images are referenced.
    """
    brand = escape(brief.brand_name or "Your Brand")
    category = escape(brief.category.title())
    title_lines = _wrap(brief.product_name, width=22, max_lines=3)
    title_size = 84 if len(title_lines) <= 2 else 68
    title_svg = "\n".join(
        f'    <text x="540" y="{392 + i * (title_size + 14)}" class="title" '
        f'font-size="{title_size}">{escape(line)}</text>'
        for i, line in enumerate(title_lines)
    )
    features = brief.features[:4]
    feature_y = 392 + len(title_lines) * (title_size + 14) + 56
    feature_svg = "\n".join(
        f'    <text x="540" y="{feature_y + i * 52}" class="feature">'
        f"✦ {escape(_wrap(feature, width=44, max_lines=1)[0])}</text>"
        for i, feature in enumerate(features)
    )
    colours_svg = ""
    if brief.colours:
        colours_y = feature_y + max(len(features), 0) * 52 + 18
        colours_svg = (
            f'    <text x="540" y="{colours_y}" class="colours">'
            f"{escape('Colours: ' + ', '.join(brief.colours[:5]))}</text>"
        )
    pill_text = "  •  ".join(part for part in (brief.offer_text, brief.price) if part)
    pill_svg = ""
    if pill_text:
        pill_label = escape(_wrap(pill_text, width=40, max_lines=1)[0])
        pill_svg = (
            '    <rect x="290" y="812" width="500" height="72" rx="36" class="pill"/>\n'
            f'    <text x="540" y="859" class="pill-text">{pill_label}</text>'
        )
    aria_label = escape(brief.product_name, {'"': "&quot;"})
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" role="img" aria-label="{aria_label} poster">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0a1633"/>
      <stop offset="1" stop-color="#13295e"/>
    </linearGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#c9972f"/>
      <stop offset="0.5" stop-color="#f2cd72"/>
      <stop offset="1" stop-color="#c9972f"/>
    </linearGradient>
  </defs>
  <style>
    text {{ font-family: 'Segoe UI', 'Noto Sans Bengali', sans-serif; text-anchor: middle; }}
    .brand {{ fill: #f2cd72; font-size: 40px; font-weight: 700; letter-spacing: 4px; }}
    .category {{ fill: #b9c6e8; font-size: 28px; letter-spacing: 6px; }}
    .title {{ fill: #ffffff; font-weight: 800; }}
    .feature {{ fill: #e8edfb; font-size: 34px; }}
    .colours {{ fill: #b9c6e8; font-size: 28px; }}
    .pill {{ fill: url(#gold); }}
    .pill-text {{ fill: #0a1633; font-size: 34px; font-weight: 700; }}
    .cta {{ fill: #ffffff; font-size: 36px; font-weight: 700; }}
    .cta-sub {{ fill: #b9c6e8; font-size: 28px; }}
  </style>
  <rect width="1080" height="1080" fill="url(#bg)"/>
  <circle cx="960" cy="90" r="210" fill="#f2cd72" opacity="0.10"/>
  <circle cx="80" cy="1010" r="240" fill="#f2cd72" opacity="0.08"/>
  <rect x="44" y="44" width="992" height="992" rx="36" fill="none" stroke="url(#gold)" stroke-width="3"/>
  <text x="540" y="150" class="brand">{brand}</text>
  <text x="540" y="208" class="category">{category}</text>
  <rect x="440" y="240" width="200" height="6" rx="3" fill="url(#gold)"/>
  <ellipse cx="540" cy="330" rx="150" ry="26" fill="#f2cd72" opacity="0.22"/>
{title_svg}
{feature_svg}
{colours_svg}
{pill_svg}
  <text x="540" y="958" class="cta">Inbox to order</text>
  <text x="540" y="1002" class="cta-sub">অর্ডার করতে ইনবক্স করুন</text>
</svg>
"""
