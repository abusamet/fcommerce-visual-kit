# SPDX-License-Identifier: MIT
"""Tests for brief validation and visual-pack generation."""

import unittest
import xml.etree.ElementTree as ET

from fcommerce_visual_kit import build_visual_pack, normalize_brief

SAREE = {
    "product_name": "Jamdani Motif Cotton Saree",
    "category": "fashion",
    "features": ["soft cotton fabric", "matching blouse piece included"],
    "colours": ["lal (red)", "nil (blue)"],
    "target_audience": "women who love traditional Bangladeshi sarees",
    "brand_name": "Rongdhonu Fashion",
}


class BriefValidationTests(unittest.TestCase):
    def test_minimal_brief_defaults(self):
        brief = normalize_brief({"product_name": "Mug"})
        self.assertEqual(brief.category, "other")
        self.assertEqual(brief.features, [])
        self.assertEqual(brief.price, "")

    def test_missing_product_name_raises(self):
        with self.assertRaises(ValueError):
            normalize_brief({"category": "fashion"})

    def test_empty_product_name_raises(self):
        with self.assertRaises(ValueError):
            normalize_brief({"product_name": "   "})

    def test_unknown_category_raises(self):
        with self.assertRaises(ValueError):
            normalize_brief({"product_name": "Mug", "category": "vehicles"})

    def test_unknown_language_raises(self):
        with self.assertRaises(ValueError):
            normalize_brief({"product_name": "Mug", "language": "fr"})

    def test_non_dict_brief_raises(self):
        with self.assertRaises(ValueError):
            normalize_brief("a saree")  # type: ignore[arg-type]

    def test_aliases_and_comma_lists(self):
        brief = normalize_brief(
            {"product": "Earbuds", "colors": "black, white", "brand": "SoundNest BD"}
        )
        self.assertEqual(brief.product_name, "Earbuds")
        self.assertEqual(brief.colours, ["black", "white"])
        self.assertEqual(brief.brand_name, "SoundNest BD")

    def test_feature_list_must_be_strings(self):
        with self.assertRaises(ValueError):
            normalize_brief({"product_name": "Mug", "features": [1, 2]})


class ImagePromptTests(unittest.TestCase):
    def setUp(self):
        self.pack = build_visual_pack(SAREE)

    def test_at_least_four_shots_with_expected_kinds(self):
        shots = [shot["shot"] for shot in self.pack["image_prompts"]]
        self.assertGreaterEqual(len(shots), 4)
        for kind in ("hero", "lifestyle", "detail_close_up", "flat_lay"):
            self.assertIn(kind, shots)

    def test_size_presets_cover_fb_formats(self):
        ratios = {shot["aspect_ratio"] for shot in self.pack["image_prompts"]}
        self.assertTrue({"1:1", "4:5", "9:16", "16:9"}.issubset(ratios))
        hero = self.pack["image_prompts"][0]
        self.assertEqual((hero["size"]["width"], hero["size"]["height"]), (1080, 1080))

    def test_every_shot_has_prompt_negative_and_guidance(self):
        for shot in self.pack["image_prompts"]:
            self.assertIn("Jamdani Motif Cotton Saree", shot["prompt"])
            self.assertIn("watermark", shot["negative_prompt"])
            self.assertTrue(shot["composition"])
            self.assertTrue(shot["lighting"])
            self.assertTrue(shot["background"])

    def test_category_tailoring_differs(self):
        fashion = build_visual_pack(SAREE)["image_prompts"][0]["prompt"]
        electronics = build_visual_pack(
            {**SAREE, "category": "electronics"}
        )["image_prompts"][0]["prompt"]
        self.assertNotEqual(fashion, electronics)
        self.assertIn("boutique", fashion)
        self.assertIn("rim lighting", electronics)


class StoryboardTests(unittest.TestCase):
    def setUp(self):
        self.pack = build_visual_pack(SAREE)
        self.scenes = self.pack["video_storyboard"]

    def test_scene_count_and_total_duration(self):
        self.assertTrue(5 <= len(self.scenes) <= 7)
        total = sum(scene["duration_s"] for scene in self.scenes)
        self.assertTrue(15 <= total <= 30)
        self.assertEqual(total, self.pack["storyboard_total_duration_s"])

    def test_scenes_are_contiguous(self):
        self.assertEqual(self.scenes[0]["start_s"], 0)
        for previous, current in zip(self.scenes, self.scenes[1:]):
            self.assertEqual(previous["end_s"], current["start_s"])
            self.assertEqual(current["duration_s"], current["end_s"] - current["start_s"])

    def test_every_scene_is_complete(self):
        for scene in self.scenes:
            self.assertTrue(scene["visual"])
            self.assertTrue(scene["camera_movement"])
            self.assertTrue(scene["on_screen_text"]["bn"])
            self.assertTrue(scene["on_screen_text"]["en"])
            self.assertTrue(scene["voiceover"]["bn"])
            self.assertTrue(scene["video_prompt"])

    def test_last_scene_is_cta(self):
        self.assertIn("Inbox", self.scenes[-1]["on_screen_text"]["en"])


class CaptionTests(unittest.TestCase):
    def test_three_language_variants(self):
        captions = build_visual_pack(SAREE)["captions"]
        self.assertIn("অর্ডার করতে ইনবক্স করুন", captions["bangla"])
        self.assertIn("Order korte inbox korun", captions["banglish"])
        self.assertIn("Inbox us to order", captions["english"])

    def test_hashtags_include_category_and_bd_tags(self):
        hashtags = build_visual_pack(SAREE)["captions"]["hashtags"]
        self.assertIn("#FashionBD", hashtags)
        self.assertIn("#Bangladesh", hashtags)
        self.assertIn("#FCommerce", hashtags)

    def test_no_price_or_offer_invented_when_absent(self):
        pack = build_visual_pack(SAREE)
        joined = " ".join(pack["captions"][key] for key in ("bangla", "banglish", "english"))
        self.assertNotIn("Tk", joined)
        self.assertNotIn("💰", joined)
        self.assertNotIn("🎁", joined)
        self.assertNotIn("💰", pack["poster_svg"])

    def test_price_and_offer_shown_when_supplied(self):
        pack = build_visual_pack(
            {**SAREE, "price": "Tk 1,450", "offer_text": "Eid offer running this week"}
        )
        self.assertIn("Tk 1,450", pack["captions"]["english"])
        self.assertIn("Eid offer running this week", pack["captions"]["bangla"])
        self.assertIn("Tk 1,450", pack["poster_svg"])


class PosterTests(unittest.TestCase):
    def test_poster_is_valid_xml_with_brand_and_product(self):
        svg = build_visual_pack(SAREE)["poster_svg"]
        root = ET.fromstring(svg)
        self.assertTrue(root.tag.endswith("svg"))
        self.assertEqual(root.attrib["viewBox"], "0 0 1080 1080")
        self.assertIn("Rongdhonu Fashion", svg)
        self.assertIn("Jamdani Motif Cotton Saree", svg)

    def test_poster_escapes_user_text(self):
        pack = build_visual_pack(
            {"product_name": "A <B> & C \"Special\"", "brand_name": "X & Y <Shop>"}
        )
        svg = pack["poster_svg"]
        ET.fromstring(svg)  # must stay valid XML
        self.assertIn("&lt;B&gt;", svg)
        self.assertIn("&amp;", svg)
        self.assertNotIn("<B>", svg)

    def test_poster_has_no_external_references(self):
        svg = build_visual_pack(SAREE)["poster_svg"]
        self.assertNotIn("http://", svg.replace("http://www.w3.org/2000/svg", ""))
        self.assertNotIn("https://", svg)
        self.assertNotIn("<image", svg)


class PackTests(unittest.TestCase):
    def test_pack_is_deterministic(self):
        self.assertEqual(build_visual_pack(SAREE), build_visual_pack(SAREE))

    def test_meta_declares_offline(self):
        meta = build_visual_pack(SAREE)["meta"]
        self.assertTrue(meta["deterministic"])
        self.assertFalse(meta["api_keys_required"])


if __name__ == "__main__":
    unittest.main()
