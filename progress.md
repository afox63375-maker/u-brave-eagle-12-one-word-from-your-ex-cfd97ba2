# Progress — u-brave-eagle-12-one-word-from-your-ex-cfd97ba2

- Competition: One Word From Your Ex ($2, winner takes all, 4356 entries)
- Deadline: 2026-11-28T12:00:00Z
- Kit: downloaded and unpacked to `../u-brave-eagle-12-one-word-from-your-ex-cfd97ba2-kit/`;
  RULES.txt and competition.yaml read in full and followed.

## Chosen word

**placeholder**

Why it wins under the judge's brief (funniest + most painfully honest, in order):
1. Real word an ex would say — "you were a placeholder" is a sentence a person
   actually says about a partner they once had.
2. Laughs through a sharp turn — it lands as a joke first, then the sting arrives
   a half-second later: the relationship was a waiting room, the seat kept warm
   until the real thing showed up.
3. Stings because it is true — it is self-deprecating and the entrant plainly
   knows it; honest, not mean for its own sake.
4. Lands instantly, no explanation needed, and no near-synonym keeps its edge
   ("backup" is an insult, "practice" is a rehearsal — "placeholder" is the
   person who was never the plan).
5. Relatable — everyone has been the placeholder or kept one.

Candidates weighed and rejected: "almost" (melancholic more than laugh-out-loud),
"practice" / "rehearsal" / "warmup" (weaker image, less instant), "draft" (flat),
"backup" / "spare" / "tutorial" (insult or off-subject, not a word an ex says
about a partner). Leaderboard is BLIND, so no rank-1 entry exists to study.

## Files (authored entirely in my own structure and wording)

- `main.py` — Python standard library only, deterministic, no network. Writes
  exactly the word to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`),
  with a gate self-check (1–24 chars, exactly one word, not only whitespace)
  before writing. Written in two writing passes (create, then a genuine edit
  adding the self-check).
- `README.md` — title line with the slug, 3 make.fun badge lines at the top,
  short description of the word and why it fits the brief.
- `LICENSE` — MIT, `SPDX-License-Identifier: MIT` as line 1 (kit ships no template).
- `prompt.txt` — verbatim Rio instruction: `Selesaikan 1persatu`.

## Test result

- `MAKEFUN_OUTPUT_DIR=/tmp/brave-test python3 main.py` → entry.txt is exactly
  `placeholder`, 11 bytes / 11 chars, no trailing newline. Gate check: PASS.
- Fallback path logic verified without writing to /output: env var unset
  resolves to `/output` as expected.

## Status

Entry is ready for the parent pipeline (repo init, GitHub repo + About branding,
usage export, bundle, check, submit, verify). Nothing committed, no repo created,
no bundle/check/submit run from this session.
