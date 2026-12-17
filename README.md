<p align="center">
  <img src="assets/banner.svg" alt="fcommerce-visual-kit banner" width="100%">
</p>

<h1 align="center">fcommerce-visual-kit</h1>

<p align="center">
  Turn a product brief into a complete AI visual pack for Facebook-commerce
  sellers — image prompts, a reel storyboard, Bangla/Banglish/English
  captions, and a ready SVG poster.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License"></a>
  <a href="https://github.com/abusamet/fcommerce-visual-kit/actions/workflows/ci.yml"><img src="https://github.com/abusamet/fcommerce-visual-kit/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
  <img src="https://img.shields.io/badge/version-0.1.0-gold.svg" alt="Version 0.1.0">
  <img src="https://img.shields.io/badge/python-3.11%2B-blue.svg" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs welcome">
</p>

## Why this exists

Bangladeshi F-commerce sellers live or die by their visuals, but most product
posts are a single phone photo with a copied caption. AI image and video
generators can produce studio-quality shots and reels — if someone writes
good prompts, plans the storyboard, and writes captions in the language
customers actually read. That creative-direction step is the bottleneck.

fcommerce-visual-kit does that step deterministically: give it a short
product brief and it returns a complete, ready-to-generate visual pack. It
runs **offline, with no API keys**, and the prompts are model-agnostic, so
they work with whichever image/video generator the seller already uses.

It is also **claim-safe by design**: price, offer, stock, and delivery claims
appear only when the seller supplies them in the brief. The kit never invents
them.

## Key features

- **5 image prompts** — hero, lifestyle/in-use, detail close-up, flat-lay,
  and wide banner — each with a negative prompt, composition/lighting/
  background guidance, and Facebook size presets (1:1 1080×1080, 4:5
  1080×1350, 9:16 1080×1920, 16:9 1920×1080).
- **6-scene reel storyboard** (28 seconds) with timings, camera movements,
  Bangla + English on-screen text and voiceover lines, and a video prompt
  per scene.
- **Captions in three voices** — Bangla script, Banglish, and English — with
  feature checklists, an inbox call-to-action, and category + Bangladesh
  hashtag sets.
- **Ready SVG poster** — navy/gold 1080×1080 poster with brand, product,
  features, colours, and (only if supplied) offer/price. Seller text is
  XML-escaped; no external fonts or images.
- **Category art direction** for fashion, electronics, beauty, food, home,
  and other products — a saree and a pair of earbuds get different settings,
  lighting, props, hooks, and hashtags.
- **Agent-ready** — `prompts/` contains a visual-director system prompt, an
  approval-first automation workflow, and the prompt formulas.
- **Deterministic template engine** — same brief, same pack, every time.
  Python 3.11+ standard library only.

## Architecture

<p align="center">
  <img src="assets/architecture.svg" alt="fcommerce-visual-kit architecture" width="100%">
</p>

A brief (JSON or CLI flags) is validated, combined with per-category art
direction, and rendered into the pack. Generation itself happens in the
seller's chosen image/video tool; a human approves before posting.

## Quick start

Install from GitHub (the package is not on PyPI):

```bash
pip install "git+https://github.com/abusamet/fcommerce-visual-kit.git"
```

Or run from a clone with no install:

```bash
git clone https://github.com/abusamet/fcommerce-visual-kit
cd fcommerce-visual-kit
PYTHONPATH=src python -m fcommerce_visual_kit --brief examples/brief_saree.json --out packs/saree
```

Quick mode with flags:

```bash
fcommerce-visual-kit \
  --product "Jamdani Motif Cotton Saree" \
  --category fashion \
  --features "soft cotton fabric,matching blouse piece included" \
  --colours "lal (red),nil (blue)" \
  --brand "Rongdhonu Fashion" \
  --out packs/saree
```

Output:

```text
Visual pack for Jamdani Motif Cotton Saree (fashion) written to packs/saree/
  image prompts: 5 shots
  storyboard: 6 scenes, 28s reel
  captions: Bangla, Banglish, English + hashtags
  files: visual_pack.json, prompts.md, captions.md, poster.svg
```

Library use:

```python
from fcommerce_visual_kit import build_visual_pack

pack = build_visual_pack({
    "product_name": "Jamdani Motif Cotton Saree",
    "category": "fashion",
    "features": ["soft cotton fabric", "matching blouse piece included"],
    "colours": ["lal (red)", "nil (blue)"],
    "brand_name": "Rongdhonu Fashion",
})

print(pack["image_prompts"][0]["prompt"])
# Professional e-commerce hero photograph of Jamdani Motif Cotton Saree in
# lal (red), nil (blue), showcasing soft cotton fabric, matching blouse piece
# included, in bright boutique interior with a softly blurred clothing rail,
# soft window daylight with gentle shadows, warm neutral backdrop with subtle
# festive bokeh, ultra sharp, true-to-life colours, advertising quality for
# Bangladeshi online shoppers, no readable text, no watermark

print(pack["captions"]["banglish"])
# Notun collection esheche ✨
# Jamdani Motif Cotton Saree — Rongdhonu Fashion
# ✅ soft cotton fabric
# ✅ matching blouse piece included
# 🎨 Rong: lal (red), nil (blue)
# 📩 Order korte inbox korun.
# #JamdaniMotifCottonSaree #FashionBD #SareeStyle #BangladeshiFashion
# #OOTDBD #Bangladesh #FCommerce #OnlineShoppingBD #Dhaka #ShopLocalBD
```

## The output pack

| File | Contents |
| --- | --- |
| `visual_pack.json` | Full structured pack: brief, image prompts, storyboard, captions, poster SVG, metadata |
| `prompts.md` | Human-readable image prompts + reel storyboard with video prompts |
| `captions.md` | Bangla, Banglish, and English caption variants ready to copy |
| `poster.svg` | 1080×1080 navy/gold poster, ready to render or convert to PNG |

Brief fields: `product_name` (required), `category`
(`fashion`/`electronics`/`beauty`/`food`/`home`/`other`), `features`,
`colours`, `target_audience`, `brand_name`, `language`, and optionally
`price` / `offer_text` — shown only when you supply them. See
[`examples/brief_saree.json`](examples/brief_saree.json) and
[`examples/brief_earbuds.json`](examples/brief_earbuds.json) (fictional
brands), and run `PYTHONPATH=src python examples/demo.py` to generate both
packs.

## Agentic prompts & automation

- [`prompts/system_agent.md`](prompts/system_agent.md) — visual-director
  agent system prompt: collect the brief, generate the pack, present for
  approval, never invent claims, never post without a human tap.
- [`prompts/automation_workflow.md`](prompts/automation_workflow.md) —
  brief → pack → generate → quality-check → human approve → post pipeline.
- [`prompts/prompt_formulas.md`](prompts/prompt_formulas.md) — the exact
  shot/storyboard/caption formulas, and how to tweak category art direction.

## Honest limitations

- This kit **generates prompts, captions, and a poster** — it does not call
  any image or video API, and generated visuals still need a human quality
  check (distorted products, wrong colours, fake text).
- Templates are deterministic, not creative AI: output quality scales with
  the brief. Rich, accurate features and colours in → better prompts out.
- Caption hooks and hashtags are starting points; sellers should adapt tone
  to their page and audience.

## Roadmap

- More categories (kids, sports, jewellery, books) with local art direction
- Eid/Ramadan/Pohela Boishakh seasonal campaign packs
- Poster themes beyond navy/gold and PNG export helper
- Optional MCP server wrapper so agents can call `build_visual_pack` as a tool

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The short version: keep output
claim-free, deterministic, and offline; add tests; use fictional examples.

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

[MIT](LICENSE) © 2026 Abu Samet Ibna Haque
