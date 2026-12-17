# Prompt formulas — how the shots are built

fcommerce-visual-kit is a deterministic template engine. Each prompt is
assembled from the brief plus category art direction, so sellers can predict
and tweak the output. These are the formulas.

## Image shots

| Shot | Formula | Preset |
| --- | --- | --- |
| Hero | `Professional e-commerce hero photograph of {product} in {colours}, showcasing {features}, in {category setting}, {lighting}, {background}, ultra sharp, true-to-life colours, advertising quality for {audience}, no readable text, no watermark` | 1:1, 1080×1080 |
| Lifestyle | `Lifestyle photograph of {category model guidance} with {product} in {colours}, {setting}, {lighting}, natural smile, relatable everyday scene for {audience}, photorealistic` | 4:5, 1080×1350 |
| Detail close-up | `Macro close-up photograph of {product} highlighting {category detail focus}, feature focus: {first feature}, {lighting}, crisp texture detail` | 1:1, 1080×1080 |
| Flat-lay | `Top-down flat-lay photograph of {product} with {category props}, styled on a clean surface, {lighting}, tidy composition with copy space` | 9:16, 1080×1920 |
| Banner | `Wide advertising banner photograph of {product} in {setting}, {lighting}, product on the right third with clean copy space on the left` | 16:9, 1920×1080 |

Every shot ships the same negative prompt (blur, distorted product, deformed
hands, extra fingers, watermark, readable text, clutter) because those are
the failure modes that make F-commerce visuals look untrustworthy.

## Reel storyboard (28 seconds, 6 scenes)

Hook (0–3s) → feature one (3–7s) → feature two (7–11s) → macro detail
(11–16s) → lifestyle (16–22s) → hero + inbox CTA (22–28s). Each scene carries
Bangla and English on-screen text and voiceover lines, a camera movement, and
a model-agnostic video prompt.

## Captions

Hook (category) + product + brand + feature checklist + colours + price/offer
**only when supplied** + inbox CTA + hashtags (product slug, category tags,
Bangladesh/F-commerce tags). Three variants: Bangla script, Banglish, English.

## Tweaking

- Change the look by editing the category art direction in
  `src/fcommerce_visual_kit/catalog.py` (setting, lighting, background, props,
  model guidance, detail focus, hashtags, hooks).
- Keep prompts claim-free: describe how the shot looks, never promise what
  the product does beyond seller-supplied features.
