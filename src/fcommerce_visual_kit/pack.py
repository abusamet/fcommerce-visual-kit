# SPDX-License-Identifier: MIT
"""Deterministic visual-pack generation: prompts, storyboard, captions."""

from __future__ import annotations

import re
from typing import Any, Mapping

from .brief import Brief, normalize_brief
from .catalog import BASE_HASHTAGS, CATEGORY_STYLES, NEGATIVE_PROMPT, SIZE_PRESETS
from .poster import render_poster_svg

__version__ = "0.1.0"


def _join(items: list[str], fallback: str = "") -> str:
    return ", ".join(items) if items else fallback


def _feature_phrase(brief: Brief, index: int = 0) -> str:
    if not brief.features:
        return "its key details"
    return brief.features[index % len(brief.features)]


def _image_prompts(brief: Brief, style: Mapping[str, Any]) -> list[dict[str, Any]]:
    product = brief.product_name
    colours = _join(brief.colours)
    colour_part = f" in {colours}" if colours else ""
    features = _join(brief.features, "clean, well-finished design")
    audience = brief.target_audience or "Bangladeshi online shoppers"
    shots = [
        {
            "shot": "hero",
            "title": "Hero product shot",
            "preset": "fb_post_square",
            "composition": "product centred, filling 70% of the frame, slight three-quarter angle, generous negative space at the top for text overlay",
            "prompt": (
                f"Professional e-commerce hero photograph of {product}{colour_part}, "
                f"showcasing {features}, in {style['setting']}, "
                f"{style['lighting']}, {style['background']}, ultra sharp, "
                f"true-to-life colours, advertising quality for {audience}, "
                "no readable text, no watermark"
            ),
        },
        {
            "shot": "lifestyle",
            "title": "Lifestyle / in-use shot",
            "preset": "fb_portrait",
            "composition": "rule-of-thirds framing, product in natural use, candid moment, vertical crop with headroom",
            "prompt": (
                f"Lifestyle photograph of {style['model_guidance']} with "
                f"{product}{colour_part}, {style['setting']}, "
                f"{style['lighting']}, natural smile, relatable everyday scene "
                f"for {audience}, photorealistic, no readable text, no watermark"
            ),
        },
        {
            "shot": "detail_close_up",
            "title": "Detail close-up",
            "preset": "fb_post_square",
            "composition": "macro framing on the most distinctive detail, shallow depth of field, diagonal composition",
            "prompt": (
                f"Macro close-up photograph of {product}{colour_part} highlighting "
                f"{style['detail_focus']}, feature focus: {_feature_phrase(brief)}, "
                f"{style['lighting']}, crisp texture detail, photorealistic, "
                "no readable text, no watermark"
            ),
        },
        {
            "shot": "flat_lay",
            "title": "Flat-lay / top-down shot",
            "preset": "story_reel_cover",
            "composition": "top-down flat-lay, product diagonal across the frame, props in the corners, centre kept clear for a headline",
            "prompt": (
                f"Top-down flat-lay photograph of {product}{colour_part} with "
                f"{style['props']}, styled on a clean surface, "
                f"{style['lighting']}, tidy composition with copy space, "
                "photorealistic, no readable text, no watermark"
            ),
        },
        {
            "shot": "banner",
            "title": "Wide banner shot",
            "preset": "landscape_banner",
            "composition": "wide cinematic framing, product on the right third, empty copy space on the left for offer text",
            "prompt": (
                f"Wide advertising banner photograph of {product}{colour_part} in "
                f"{style['setting']}, {style['lighting']}, {style['background']}, "
                "product placed on the right third with clean copy space on the "
                "left, photorealistic, no readable text, no watermark"
            ),
        },
    ]
    result: list[dict[str, Any]] = []
    for shot in shots:
        preset = SIZE_PRESETS[str(shot["preset"])]
        result.append(
            {
                "shot": shot["shot"],
                "title": shot["title"],
                "prompt": shot["prompt"],
                "negative_prompt": NEGATIVE_PROMPT,
                "aspect_ratio": preset["aspect_ratio"],
                "size": {
                    "preset": shot["preset"],
                    "label": preset["label"],
                    "width": preset["width"],
                    "height": preset["height"],
                },
                "composition": shot["composition"],
                "lighting": style["lighting"],
                "background": style["background"],
            }
        )
    return result


def _storyboard(brief: Brief, style: Mapping[str, Any]) -> list[dict[str, Any]]:
    product = brief.product_name
    colours = _join(brief.colours)
    colour_part = f" in {colours}" if colours else ""
    plan = [
        # start, end, visual, camera, text_bn, text_en, vo_bn, vo_en
        (
            0, 3,
            f"Fast reveal of {product}{colour_part} in {style['setting']}",
            "quick push-in",
            str(style["hook_bn"]), str(style["hook_en"]),
            str(style["hook_bn"]) + "!", str(style["hook_en"]) + "!",
        ),
        (
            3, 7,
            f"Close look at {_feature_phrase(brief, 0)}",
            "slow pan left to right",
            _feature_phrase(brief, 0), _feature_phrase(brief, 0),
            f"দেখুন, {_feature_phrase(brief, 0)}",
            f"Take a look: {_feature_phrase(brief, 0)}",
        ),
        (
            7, 11,
            f"Demonstrating {_feature_phrase(brief, 1)} in everyday use",
            "handheld follow shot",
            _feature_phrase(brief, 1), _feature_phrase(brief, 1),
            f"আরও আছে {_feature_phrase(brief, 1)}",
            f"There is also {_feature_phrase(brief, 1)}",
        ),
        (
            11, 16,
            f"Macro detail: {style['detail_focus']}",
            "slow dolly-in to macro",
            "কাছ থেকে দেখুন", "See the detail up close",
            "কাছ থেকে দেখলেই বুঝবেন",
            "The detail speaks for itself",
        ),
        (
            16, 22,
            f"Lifestyle moment: {style['model_guidance']}",
            "gentle orbit shot",
            "প্রতিদিনের ব্যবহারের জন্য", "Made for everyday use",
            "প্রতিদিনের ব্যবহারে মানানসই",
            "Fits naturally into everyday life",
        ),
        (
            22, 28,
            f"Final hero frame of {product} with brand space above",
            "static hero frame with slow zoom-out",
            "অর্ডার করতে ইনবক্স করুন", "Inbox to order",
            "অর্ডার করতে আজই ইনবক্স করুন",
            "Inbox us today to order",
        ),
    ]
    scenes: list[dict[str, Any]] = []
    for index, (start, end, visual, camera, text_bn, text_en, vo_bn, vo_en) in enumerate(plan, start=1):
        scenes.append(
            {
                "scene": index,
                "start_s": start,
                "end_s": end,
                "duration_s": end - start,
                "visual": visual,
                "camera_movement": camera,
                "on_screen_text": {"bn": text_bn, "en": text_en},
                "voiceover": {"bn": vo_bn, "en": vo_en},
                "video_prompt": (
                    f"{visual}, {camera}, {style['lighting']}, "
                    f"{style['background']}, photorealistic vertical video, "
                    "smooth motion, no readable text, no watermark"
                ),
            }
        )
    return scenes


def _hashtags(brief: Brief, style: Mapping[str, Any]) -> list[str]:
    tags: list[str] = []
    slug = re.sub(r"[^A-Za-z0-9]+", "", brief.product_name.title().replace(" ", ""))
    if slug:
        tags.append(f"#{slug}")
    for tag in list(style["hashtags"]) + BASE_HASHTAGS:  # type: ignore[arg-type]
        if tag not in tags:
            tags.append(str(tag))
    return tags


def _captions(brief: Brief, style: Mapping[str, Any]) -> dict[str, Any]:
    product = brief.product_name
    brand_line = f" — {brief.brand_name}" if brief.brand_name else ""
    features_bn = "\n".join(f"✅ {feature}" for feature in brief.features)
    features_en = "\n".join(f"✅ {feature}" for feature in brief.features)
    colours_bn = f"\n🎨 রং: {', '.join(brief.colours)}" if brief.colours else ""
    colours_banglish = f"\n🎨 Rong: {', '.join(brief.colours)}" if brief.colours else ""
    colours_en = f"\n🎨 Colours: {', '.join(brief.colours)}" if brief.colours else ""
    price_bn = f"\n💰 দাম: {brief.price}" if brief.price else ""
    price_banglish = f"\n💰 Daam: {brief.price}" if brief.price else ""
    price_en = f"\n💰 Price: {brief.price}" if brief.price else ""
    offer_bn = f"\n🎁 {brief.offer_text}" if brief.offer_text else ""
    offer_en = f"\n🎁 {brief.offer_text}" if brief.offer_text else ""
    audience_bn = f"\n{brief.target_audience}-এর জন্য।" if brief.target_audience else ""
    audience_en = f"\nMade for {brief.target_audience}." if brief.target_audience else ""
    hashtags = _hashtags(brief, style)
    tag_line = " ".join(hashtags)

    bangla = (
        f"{style['hook_bn']} ✨\n{product}{brand_line}\n"
        + (f"{features_bn}\n" if features_bn else "")
        + f"{colours_bn}{price_bn}{offer_bn}{audience_bn}\n"
        "📩 অর্ডার করতে ইনবক্স করুন।\n"
        f"{tag_line}"
    ).replace("\n\n", "\n")
    banglish = (
        f"{style['hook_banglish']} ✨\n{product}{brand_line}\n"
        + (f"{features_en}\n" if features_en else "")
        + f"{colours_banglish}{price_banglish}{offer_en}\n"
        "📩 Order korte inbox korun.\n"
        f"{tag_line}"
    ).replace("\n\n", "\n")
    english = (
        f"{style['hook_en']} ✨\n{product}{brand_line}\n"
        + (f"{features_en}\n" if features_en else "")
        + f"{colours_en}{price_en}{offer_en}{audience_en}\n"
        "📩 Inbox us to order.\n"
        f"{tag_line}"
    ).replace("\n\n", "\n")
    return {
        "bangla": bangla,
        "banglish": banglish,
        "english": english,
        "hashtags": hashtags,
    }


def build_visual_pack(brief: Mapping[str, Any] | Brief) -> dict[str, Any]:
    """Build a complete AI visual pack from a product brief.

    Returns a JSON-serializable dict with ``image_prompts``,
    ``video_storyboard``, ``captions``, and ``poster_svg``. Deterministic:
    the same brief always produces the same pack, offline, with no API keys.
    """
    normalized = normalize_brief(brief)
    style = CATEGORY_STYLES[normalized.category]
    storyboard = _storyboard(normalized, style)
    return {
        "product": normalized.product_name,
        "category": normalized.category,
        "brand": normalized.brand_name,
        "brief": normalized.to_dict(),
        "image_prompts": _image_prompts(normalized, style),
        "video_storyboard": storyboard,
        "storyboard_total_duration_s": sum(s["duration_s"] for s in storyboard),
        "captions": _captions(normalized, style),
        "poster_svg": render_poster_svg(normalized),
        "meta": {
            "generator": "fcommerce-visual-kit",
            "version": __version__,
            "deterministic": True,
            "api_keys_required": False,
            "notes": (
                "Prompts are model-agnostic templates for image/video "
                "generators. Price and offer text appear only when supplied "
                "in the brief."
            ),
        },
    }


def render_prompts_md(pack: Mapping[str, Any]) -> str:
    """Render image prompts and the storyboard as Markdown."""
    lines = [f"# Visual prompts — {pack['product']}", "", "## Image prompts", ""]
    for shot in pack["image_prompts"]:  # type: ignore[index]
        lines += [
            f"### {shot['title']} ({shot['aspect_ratio']}, "
            f"{shot['size']['width']}x{shot['size']['height']})",
            "",
            f"**Prompt:** {shot['prompt']}",
            "",
            f"**Negative prompt:** {shot['negative_prompt']}",
            "",
            f"**Composition:** {shot['composition']}",
            "",
        ]
    lines += ["## Reel storyboard", ""]
    for scene in pack["video_storyboard"]:  # type: ignore[index]
        lines += [
            f"### Scene {scene['scene']} ({scene['start_s']}–{scene['end_s']}s)",
            "",
            f"- **Visual:** {scene['visual']}",
            f"- **Camera:** {scene['camera_movement']}",
            f"- **On-screen text (BN):** {scene['on_screen_text']['bn']}",
            f"- **On-screen text (EN):** {scene['on_screen_text']['en']}",
            f"- **Voiceover (BN):** {scene['voiceover']['bn']}",
            f"- **Voiceover (EN):** {scene['voiceover']['en']}",
            f"- **Video prompt:** {scene['video_prompt']}",
            "",
        ]
    return "\n".join(lines)


def render_captions_md(pack: Mapping[str, Any]) -> str:
    """Render the three caption variants as Markdown."""
    captions = pack["captions"]  # type: ignore[index]
    return (
        f"# Captions — {pack['product']}\n\n"
        f"## Bangla\n\n{captions['bangla']}\n\n"
        f"## Banglish\n\n{captions['banglish']}\n\n"
        f"## English\n\n{captions['english']}\n"
    )
