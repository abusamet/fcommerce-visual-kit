# Contributing

Thanks for helping Bangladeshi F-commerce sellers make better visuals.

## Ground rules

- **Claim-free output.** Generated prompts, captions, and posters must never
  invent a price, discount, stock level, delivery claim, or product benefit.
  Seller-supplied facts only.
- **Deterministic and offline.** No API keys, no network calls, Python
  standard library only. The same brief must always produce the same pack.
- **Fictional examples.** Example brands, products, and prices must be clearly
  fictional; never commit a real seller's data.

## Development

```bash
git clone https://github.com/abusamet/fcommerce-visual-kit
cd fcommerce-visual-kit
PYTHONPATH=src python -m unittest discover -s tests -v
PYTHONPATH=src python examples/demo.py
```

## Adding a category or improving art direction

Category styling lives in `src/fcommerce_visual_kit/catalog.py`. A new
category needs: setting, lighting, background, props, model guidance, detail
focus, hashtags, and hooks in Bangla, Banglish, and English — plus tests
showing its prompts differ from existing categories.

## Pull requests

Keep changes focused, add tests for new behaviour, and update the README and
CHANGELOG when user-facing output changes.
