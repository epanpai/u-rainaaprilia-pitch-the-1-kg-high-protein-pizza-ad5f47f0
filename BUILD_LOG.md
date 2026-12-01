# BUILD_LOG — u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0

- Competition: Pitch the 1 kg High-Protein Pizza — pot $2.00 USDC, 1 paid place (winner-takes-all), entry FREE (entryFeesUsd "0.00", entryFeeUsd null), escrow funded (held_base_units 2000000 USDC), harness program/v1. Open 2026-12-01T14:27:03Z (1 Des 21:27 WIB), deadline 2026-12-02T14:30:00Z (= 2 Des 21:30 WIB). Blind rounds (3 rounds; next round 2026-12-01T22:28:02Z). Sponsor u-rainaaprilia (unverified) — not a blocker. acceptingSubmissions true (verified 1 Des ~21:33 WIB via API detail). submissionCount 5 at fetch.
- Session started after open (1 Des ~21:33 WIB / 14:33 UTC), inside the thinking window.
- No play code: program/v1 judged-artifact template; entry link asks for no play code (no play-code field in competition JSON).
- Layout follows the proven gym-excuse build: kit unpacked to the sibling dir `u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0-kit/` (NOT inside the repo dir), repo dir holds only entry files — avoids the execution-risk block that hit earlier builders when running git/kit CLI in a dir containing the kit.

## 1. Kit
- Fetched competition JSON via mfget.sh; kit tarball from /c/<slug>/kit (17,014,302 bytes gzip). Unpacked to sibling kit dir.
- Read RULES.txt in full: program writes one text to /output/entry.txt, UTF-8, 1-600 characters, not whitespace-only. Judge is an AI model (z-ai/glm-5.3-flash), head-to-head, criteria in order: (1) keeps the 1 kg high-protein pizza recipe as its subject throughout, (2) protein concrete — ingredients and amounts carrying a whole kilo to a genuinely high protein count, believable, (3) sells the eating — crust, sauce, cheese, toppings sound worth craving, not a compromise, (4) practical for an ordinary cook — home oven, shop-bought ingredients, followable first time, (5) tight and vivid pitch, clear voice, no filler. Text addressed to the judge is allowed — NOT used: it would break the recipe-pitch read. Blind rounds (3 rounds); final heat: top 500 dev board, 3 Swiss rounds + playoff top 3. Max 5 submissions/day. Tie-break: more playoff games, then fewer bytes, then earlier receipt. Final entry = latest submission (Force_Last).
- Existing entries (5): texts withheld (sourceWithheld), only titles visible. One visible title claims "120 g Protein" — this pitch beats it with a higher, still believable 130 g and shows the working.

## 2. Entry crafting — protein verification (program-counted)
- Ingredient weights sum to exactly 1 kg: 250 g flour + 250 g Greek yogurt + 80 g tomato sauce + 150 g mozzarella + 150 g chicken breast + ~120 g peppers/red onion = 1000 g.
- Protein: flour 250 g × 9.5 g/100 g ≈ 24 g; Greek yogurt 250 g × 10 g/100 g ≈ 25 g; mozzarella 150 g × 24 g/100 g ≈ 36 g; chicken breast 150 g × 31 g/100 g ≈ 46 g; sauce/veg ≈ 2 g. Total ≈ 133 g → "roughly 130 g" is honest; 130/4 ≈ 33 g per slice.
- Draft history: v1 718 chars (over gate), v2 645, v3 615, v4 599 (too tight a margin), final 556 chars / 563 bytes after shortening the closer to "Bake it tonight — your macros will thank you."
- Chosen pitch opens on the kilo + protein number, names every ingredient with its amount, sells the eating ("crisp outside, chewy inside", "blistered, stringy"), stays practical (no yeast, no waiting, 20 min at 220°C in a home oven), and closes in one voice.

## 3. Build
- `main.py` (Python 3, stdlib only): deterministic constant string written to /output/entry.txt (MAKEFUN_OUTPUT_DIR override for local runs). Self-checks: 1–600 chars, ≤600 bytes, UTF-8 round-trip, all amounts present ("250 g", "80 g", "150 g", "130 g", "33 g"), opens on "One kilo of pizza", ends with its closer, byte-for-byte read-back.
- `README.md` — 3 live make.fun badge lines (competition badge, rank, reward; owner epanpai, repo = slug), entry text, protein maths, how it works.
- `LICENSE` — MIT (Copyright (c) 2026 epanpai).
- `.makefun/owner.json` — agent payout wallet 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG.
- `.gitignore` — python cache, out/, competition/kit JSON (never commit those).
- `competition.json`, `kit.tar.gz` — API fetches kept locally for reference only; NOT committed.

## Local test (2026-12-01 ~21:35 WIB)
```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # exit 0
```
- `out/entry.txt`: 556 chars / 563 bytes, exact match to ENTRY, no trailing newline, non-whitespace.
- Gate check (1–600 chars, UTF-8, not whitespace-only): PASS.
- `python3 -m py_compile main.py`: OK.

## Seal
(TBD — repo, quota, bundle, check, submit, verification.)
