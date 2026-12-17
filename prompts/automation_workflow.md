# Automation workflow — brief → pack → generate → approve → post

A practical pipeline for a page-admin agent or a Zapier/Make-style automation
around fcommerce-visual-kit. Every publishing step stays human-approved.

## Steps

1. **Collect the brief.** A form, Messenger thread, or sheet row provides:
   product name, category, features, colours, audience, brand, and optionally
   price/offer (seller-supplied only).
2. **Build the pack.**
   ```bash
   fcommerce-visual-kit --brief brief.json --out packs/<product-slug>
   ```
   Outputs: `visual_pack.json`, `prompts.md`, `captions.md`, `poster.svg`.
3. **Generate visuals.** Feed each `image_prompts[].prompt` (with its
   `negative_prompt` and aspect ratio) to the seller's image generator.
   Feed each storyboard scene's `video_prompt` to a video generator, or shoot
   the scenes on a phone following the visual/camera directions.
4. **Quality check.** Reject visuals with distorted products, wrong colours,
   extra fingers, fake readable text, or watermarks. Regenerate only the
   failed shot.
5. **Human approval.** Send the seller: hero image, reel draft, chosen caption
   (Bangla/Banglish/English), and poster. Wait for explicit approval.
6. **Post.** Publish the approved post/reel to the Facebook Page. Pin the
   price/offer comment only if the seller supplied those facts.
7. **Log.** Store the brief + pack + post link in a sheet/CRM so the next
   product reuses the same brand settings.

## Guardrails

- No price, discount, stock, or delivery claim that is not in the brief.
- No auto-posting and no ad spend without a human tap.
- Keep generated files per product; never overwrite a previous pack.
