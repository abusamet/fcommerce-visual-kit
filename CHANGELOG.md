# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-12-18

### Added

- Deterministic visual-pack engine (`build_visual_pack`) turning a product
  brief into 5 image-generation prompts with Facebook size presets.
- 6-scene, 28-second reel storyboard with camera movements, Bangla/English
  on-screen text and voiceover lines, and per-scene video prompts.
- Bangla, Banglish, and English caption variants with hashtag sets; price and
  offer text appear only when supplied in the brief.
- Navy/gold 1080×1080 SVG poster renderer with XML-escaped seller text.
- CLI (`fcommerce-visual-kit`, `python -m fcommerce_visual_kit`) writing
  `visual_pack.json`, `prompts.md`, `captions.md`, and `poster.svg`.
- Category art direction for fashion, electronics, beauty, food, home, other.
- Agent prompts, examples with fictional brands, tests, and CI.
