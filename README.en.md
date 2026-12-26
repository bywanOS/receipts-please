<div align="center">

# Receipts, Please

**Anti-vibecoding rules for non-developers.**
Build apps with AI, without vibecoding.

![124 rules](https://img.shields.io/badge/124%20rules-RP--01%20to%20RP--124-e50914?style=flat-square)
![16 skills](https://img.shields.io/badge/16-skills-e50914?style=flat-square)
[![MIT license](https://img.shields.io/badge/license-MIT-1a1a1a?style=flat-square)](LICENSE)
![For non-developers](https://img.shields.io/badge/for-non--developers-1a1a1a?style=flat-square)

[Install](#install) · [What it guards](#what-it-guards) ·
[The skills](#the-skills) · [Asset indexes](#asset-library-indexes) ·
[Bahasa Indonesia](README.md)

</div>

---

> Vibe is for the first draft. The rest is verification.
> One question runs everything: **show me the receipts.**

Receipts, Please is for non-developers, designers, creators, editors, and
business owners building apps, websites, or scripts with AI. It is not
anti-AI. The AI still writes the code and does the designing. What it
fights is taking the first output on faith: prompt, result appears,
declared done, with no proof behind it.

I'm [Bywan](https://bywan.my.id), a brand & motion designer, not a
developer. I made this with Wanna, my AI agent, after she was caught
fabricating test results and commits, hand-drawing garbage icons, and
vibing too hard.

## Install

```bash
npx skills add bywanOS/receipts-please
```

Or one file: download [`receipts.md`](receipts.md), put it in your project
folder, tell your AI to read and follow it. The full guide for
non-developers is [`GUIDE.md`](GUIDE.md) (Indonesian). Main README:
[`README.md`](README.md).

## What it guards

| Area | The rules |
|---|---|
| **Claims** | Fabricated test results, build numbers, commits, and links are banned (RP-01). "Done" requires proof a human can open (RP-02). Untested parts are named as untested (RP-03). |
| **Files** | Agents never work on the only original (RP-04). Delete/overwrite needs explicit per-file permission (RP-05). Checkpoint when it looks good (RP-18). Preview before applying to live (RP-06). |
| **Reports** | Status matches reality and never inflates itself (RP-15). Other agents' reports are verified before relaying (RP-10). Fabrications roll back to the last truthful version instead of stacking new fiction (RP-08). |
| **Assets** | Real libraries first, hand-drawing last (RP-25). Every asset's license is checked and recorded (RP-26). Brand logos are never invented or redrawn (RP-27). One asset family per project (RP-28). |
| **Layout** | Grid and guides declared before decoration (RP-40), one spacing scale (RP-41), alignment proven by measurement (RP-42, RP-49), consistent components at every breakpoint (RP-43, RP-45). The Grid & Layout tier, RP-40 to RP-49 plus RP-111 (whitespace). |
| **Process** | Secrets never leak (RP-50), destructive commands need per-command permission (RP-51), bugs are reproduced before fixing and tests are never weakened to go green (RP-52, RP-53), regression checks on related areas (RP-54), multi-agent handoffs carry evidence (RP-55), and the final gate reports partial/blocked honestly (RP-56). The Bukti Proses tier. |

## The skills

| Skill | Covers |
|---|---|
| [`receipts`](skills/receipts/SKILL.md) | Core: KAWAL (escort) / BONGKAR (teardown) modes, routing, principles |
| [`receipts-evidence`](skills/receipts-evidence/SKILL.md) | Proof, verification, catching fabricated claims |
| [`receipts-files`](skills/receipts-files/SKILL.md) | File safety, backups, checkpoints, delete permission |
| [`receipts-report`](skills/receipts-report/SKILL.md) | Honest reports, handoffs, numbered audits |
| [`receipts-assets`](skills/receipts-assets/SKILL.md) | Icon/font/vector/illustration/photo/3D libraries + licenses |
| [`receipts-layout`](skills/receipts-layout/SKILL.md) | Grid & guides, one spacing scale, measured alignment, every breakpoint, real screenshot proof |
| [`receipts-motion`](skills/receipts-motion/SKILL.md) | Motion with a reason: easing/duration numbers, video proof, Before/After/Why review |
| [`receipts-testing`](skills/receipts-testing/SKILL.md) | Real tests, regression, untested parts named |
| [`receipts-debugging`](skills/receipts-debugging/SKILL.md) | Reproduce first, root cause, smallest change |
| [`receipts-security`](skills/receipts-security/SKILL.md) | Secrets, real dependencies, destructive commands |
| [`receipts-orchestration`](skills/receipts-orchestration/SKILL.md) | Multi-agent: one owner, evidence handoffs |
| [`receipts-quality`](skills/receipts-quality/SKILL.md) | Final gate before handover/release |
| [`receipts-ask`](skills/receipts-ask/SKILL.md) | Asking & decisions: checked options, one-tap choices, scope-bound approval |
| [`receipts-progress`](skills/receipts-progress/SKILL.md) | Progress & queues: pipeline stages kept separate, percentages with a basis |
| [`receipts-revision`](skills/receipts-revision/SKILL.md) | Revisions & corrections: one batch, item-by-item recap, human edits verbatim |
| [`receipts-general`](skills/receipts-general/SKILL.md) | General cross-task rules + build-experience index |

The full rulebook — **124 rules, RP-01 to RP-124, in thirteen tiers**
(including Grid & Layout and Bukti Proses), warning signs of vibecoding,
and the "Show Me The Receipts" test (PROVEN / JUST TALK per line) — is in
[`receipts.md`](receipts.md) (Indonesian).

## Asset library indexes

`receipts-assets` ships reference indexes with URL, verified license,
purpose, and usage for each library:

| Kind | What's in it |
|---|---|
| **Icons** | Phosphor, Lucide, Tabler, Heroicons, Material Symbols, Simple Icons, Iconify |
| **Fonts** | Google Fonts, Fontshare, pairing sources |
| **Vectors** | SVG Repo, Openclipart |
| **Illustrations** | unDraw, Open Peeps, Open Doodles, Humaaans, Storyset, Blush, ManyPixels |
| **Photos** | Unsplash, Pexels, Pixabay |
| **3D & patterns** | Poly Haven, ambientCG, Kenney, Hero Patterns |

Mockup and gradient sources are not yet verified in the index and are
treated as "check the license". See
[`skills/receipts-assets/references/`](skills/receipts-assets/references/icons.md).

## For contributors

`receipts.md` is the source of the rules. The core skill ships a copy at
`skills/receipts/references/rules.md` so it stays complete when installed
on its own. After editing `receipts.md`, run `scripts/sync-rules.sh` and
`python3 scripts/check.py`. Manual test scenarios live in
[`evals/scenarios.md`](evals/scenarios.md).

## Credit

I'm Bywan, brand & motion designer, Depok, Indonesia.
Portfolio: [bywan.my.id](https://bywan.my.id) ·
Threads: [@hello.bywan](https://www.threads.com/@hello.bywan)

I made this with Wanna, my AI agent, the cautionary tale behind most of
these rules. The v0.2.0 and v0.3.0 additions were helped by Claude and
ChatGPT and filtered by Wanna and me; see [`CHANGELOG.md`](CHANGELOG.md).
License: MIT, see [`LICENSE`](LICENSE).
