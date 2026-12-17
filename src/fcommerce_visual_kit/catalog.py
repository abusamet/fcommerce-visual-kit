# SPDX-License-Identifier: MIT
"""Category styling, size presets, and hashtag catalogues."""

from __future__ import annotations

SIZE_PRESETS: dict[str, dict[str, object]] = {
    "fb_post_square": {
        "label": "Facebook post (square)",
        "aspect_ratio": "1:1",
        "width": 1080,
        "height": 1080,
    },
    "fb_portrait": {
        "label": "Facebook portrait post",
        "aspect_ratio": "4:5",
        "width": 1080,
        "height": 1350,
    },
    "story_reel_cover": {
        "label": "Story / reel cover",
        "aspect_ratio": "9:16",
        "width": 1080,
        "height": 1920,
    },
    "landscape_banner": {
        "label": "Landscape banner / thumbnail",
        "aspect_ratio": "16:9",
        "width": 1920,
        "height": 1080,
    },
}

# Deterministic per-category art direction. Wording stays claim-free: it
# describes how a shot should look, never what the product supposedly does
# beyond the seller-supplied features.
CATEGORY_STYLES: dict[str, dict[str, object]] = {
    "fashion": {
        "setting": "bright boutique interior with a softly blurred clothing rail",
        "lighting": "soft window daylight with gentle shadows",
        "background": "warm neutral backdrop with subtle festive bokeh",
        "props": "folded matching fabric and simple jewellery placed beside the product",
        "model_guidance": "a Bangladeshi model wearing the product naturally, relaxed pose",
        "detail_focus": "fabric weave, stitching, border work and colour accuracy",
        "hashtags": ["#FashionBD", "#SareeStyle", "#BangladeshiFashion", "#OOTDBD"],
        "hook_bn": "নতুন কালেকশন এসেছে",
        "hook_banglish": "Notun collection esheche",
        "hook_en": "A new piece for your wardrobe",
    },
    "electronics": {
        "setting": "dark studio desk setup with a subtle blue accent glow",
        "lighting": "crisp rim lighting and controlled reflections",
        "background": "matte dark surface with a soft gradient backdrop",
        "props": "charging cable and carrying case arranged neatly nearby",
        "model_guidance": "hands holding the product at a natural angle, face out of frame",
        "detail_focus": "buttons, ports, finish and build quality",
        "hashtags": ["#GadgetBD", "#TechBD", "#ElectronicsBD", "#GadgetLovers"],
        "hook_bn": "আপনার প্রতিদিনের গ্যাজেট",
        "hook_banglish": "Apnar protidiner gadget",
        "hook_en": "Your everyday tech companion",
    },
    "beauty": {
        "setting": "clean vanity table with soft pastel tones",
        "lighting": "diffused beauty lighting, soft and even",
        "background": "pastel backdrop with gentle floral shadows",
        "props": "fresh flower petals and a small mirror beside the product",
        "model_guidance": "a model holding the product near the cheek, natural look",
        "detail_focus": "texture, packaging finish and shade accuracy",
        "hashtags": ["#BeautyBD", "#SkincareBD", "#MakeupBD", "#GlowBD"],
        "hook_bn": "আপনার যত্নের জন্য",
        "hook_banglish": "Apnar jotner jonno",
        "hook_en": "A little care for your routine",
    },
    "food": {
        "setting": "rustic wooden table in a warm home kitchen",
        "lighting": "warm side light with visible gentle steam where suitable",
        "background": "softly blurred kitchen shelves",
        "props": "fresh ingredients used in the dish arranged around the plate",
        "model_guidance": "hands serving the food, face out of frame",
        "detail_focus": "texture, freshness and portion presentation",
        "hashtags": ["#FoodBD", "#DhakaFood", "#BangladeshiFood", "#FoodieBD"],
        "hook_bn": "ঘরের স্বাদ এখন আপনার দরজায়",
        "hook_banglish": "Ghorer shaad ekhon apnar dorjay",
        "hook_en": "Homemade taste, ready to enjoy",
    },
    "home": {
        "setting": "cozy Bangladeshi living room corner with indoor plants",
        "lighting": "natural window light, bright and airy",
        "background": "tidy room interior with soft neutral walls",
        "props": "a cushion, a book and a cup of tea placed nearby",
        "model_guidance": "a person using the product comfortably at home",
        "detail_focus": "material finish, joints and practical details",
        "hashtags": ["#HomeDecorBD", "#HomeBD", "#InteriorBD", "#LivingBD"],
        "hook_bn": "আপনার ঘরের জন্য সুন্দর একটি সংযোজন",
        "hook_banglish": "Apnar ghorer jonno shundor ekti shongjojon",
        "hook_en": "A lovely addition to your home",
    },
    "other": {
        "setting": "clean studio tabletop",
        "lighting": "bright even studio lighting",
        "background": "plain light backdrop with a soft shadow",
        "props": "minimal props that do not distract from the product",
        "model_guidance": "hands presenting the product to the camera",
        "detail_focus": "shape, finish and key functional details",
        "hashtags": ["#ShopBD", "#OnlineShopBD"],
        "hook_bn": "আপনার জন্য নতুন কিছু",
        "hook_banglish": "Apnar jonno notun kichu",
        "hook_en": "Something new for you",
    },
}

BASE_HASHTAGS = [
    "#Bangladesh",
    "#FCommerce",
    "#OnlineShoppingBD",
    "#Dhaka",
    "#ShopLocalBD",
]

NEGATIVE_PROMPT = (
    "blurry, low resolution, distorted product shape, deformed hands, "
    "extra fingers, watermark, readable text, logo, cluttered background, "
    "oversaturated colours, cartoon, illustration"
)
