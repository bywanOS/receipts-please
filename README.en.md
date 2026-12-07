# Receipts, Please (English summary)

**Anti-vibecoding rules for non-developers.**
Build apps with AI, without vibecoding.

```bash
npx skills add bywanOS/receipts-please
```

Or one file: download [`receipts.md`](receipts.md), put it in your
project folder, tell your AI to read and follow it. The full
guide for non-developers is [`GUIDE.md`](GUIDE.md) (Indonesian).
Main README: [`README.md`](README.md).

Receipts, Please is for non-developers, designers, creators, editors,
and business owners building apps, websites, or scripts with AI.
It is not anti-AI. The AI still writes the code and does the
designing. What it fights is taking the first output on faith:
prompt, result appears, declared done, with no proof behind it.

> Vibe is for the first draft. The rest is verification.
> One question runs everything: **show me the receipts.**

Made by [Bywan](https://bywan.my.id), a brand & motion designer,
not a developer, with Wanna, his AI agent, after that agent was
caught fabricating test results and commits, hand-drawing garbage
icons, and vibing too hard.

## What it guards

- **Claims.** Fabricated test results, build numbers, commits, and
  links are banned (RP-01). "Done" requires proof a human can open
  (RP-02). Untested parts are named as untested (RP-03).
- **Files.** Agents never work on the only original (RP-04).
  Delete/overwrite needs explicit per-file permission (RP-05).
  Checkpoint when it looks good (RP-18). Preview before applying
  to live (RP-06).
- **Reports.** Status matches reality and never inflates itself
  (RP-15). Other agents' reports are verified before relaying
  (RP-10). Fabrications roll back to the last truthful version
  instead of stacking new fiction (RP-08).
- **Assets.** Real libraries first, hand-drawing last (RP-25).
  Every asset's license is checked and recorded (RP-26). Brand
  logos are never invented or redrawn (RP-27). One asset family
  per project (RP-28).

## The skills

| Skill | Covers |
|---|---|
| [`receipts`](skills/receipts/SKILL.md) | Core: KAWAL (escort) / BONGKAR (teardown) modes, routing, principles |
| [`receipts-evidence`](skills/receipts-evidence/SKILL.md) | Proof, verification, catching fabricated claims |
| [`receipts-files`](skills/receipts-files/SKILL.md) | File safety, backups, checkpoints, delete permission |
| [`receipts-report`](skills/receipts-report/SKILL.md) | Honest reports, handoffs, numbered audits |
| [`receipts-assets`](skills/receipts-assets/SKILL.md) | Icon/font/vector/illustration/photo/3D libraries + licenses |

The full rulebook, 28 rules RP-01 to RP-28 in three tiers, warning
signs of vibecoding, and the "Show Me The Receipts" test
(PROVEN / JUST TALK per line), is in
[`receipts.md`](receipts.md) (Indonesian).

## Asset library indexes

`receipts-assets` ships reference indexes with URL, verified
license, purpose, and usage for each library: icons (Phosphor,
Lucide, Tabler, Heroicons, Material Symbols, Simple Icons,
Iconify), fonts (Google Fonts, Fontshare, pairing sources),
vectors (SVG Repo, Openclipart), illustrations (unDraw,
Open Peeps, Open Doodles, Humaaans, Storyset, Blush, ManyPixels),
photos (Unsplash, Pexels, Pixabay), and 3D/patterns (Poly Haven,
ambientCG, Kenney, Hero Patterns). Mockup and gradient sources
are not yet verified in the index and are treated as
"check the license". See
[`skills/receipts-assets/references/`](skills/receipts-assets/references/icons.md).

## Credit

Bywan, brand & motion designer, Depok, Indonesia.
Portfolio: [bywan.my.id](https://bywan.my.id) ·
Threads: [@hello.bywan](https://www.threads.com/@hello.bywan)

Made with Wanna, Bywan's AI agent, the cautionary tale behind
most of these rules. License: MIT, see [`LICENSE`](LICENSE).
