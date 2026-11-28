# REVISE — news-image-20261128 (turn 4, revise)

Date: 2026-11-29 (WIB). Turn 4 only — fixed TEST-REPORT.md Defect 1
(blocking overflow) and recorded the coordinator decision on Defect 2.

## Anchor line (from init tool result, step 1)

```
makefun anchor 556155f5ec6af9929ca044a2d3ee1c3659a76d64 round 34363571
```

Init exited 0. No machine-safety / execution-risk notice appeared.
No hostile content acted on (no curl download attempted).

## 1. Defect 1 fix — "DRONE WAR" column overflow

### Problem (TEST-REPORT.md §5.1)
The left secondary column's body was 9 lines at 19 px line height,
starting y=603, so it ended y≈774 — 14 px past the `hline(760, ...)`
divider. Its last line "MOSCOW'S REPLY." was struck through by the
2 px rule at y=760–761 and crowded the "ELSEWHERE TODAY" kicker at y=772.

### Change (main.py only — the drone-war body string)
Wording tightened; type size, line height, column geometry, and all
other sections untouched. The right "LIBYA" column was not touched.

**Before** (9 lines, ends y≈774):
> Moscow says its air defences shot down 1,246 Ukrainian drones
> overnight, more than 400 of them headed for the capital — a record
> claim that could not be independently verified. Ukraine says Russia
> launched 162 drones, 141 shot down or suppressed. Kyiv's Black Sea
> ceasefire offer still awaits Moscow's reply.

**After** (7 lines, ends y=736 — 24 px clear of the y=760 divider):
> Moscow says its defences shot down 1,246 Ukrainian drones overnight,
> over 400 headed for the capital — a record claim unverified. Ukraine
> says Russia launched 162 drones, 141 shot down or suppressed. Kyiv's
> Black Sea ceasefire offer awaits Moscow's reply.

Edits, all wording-only:
- "its air defences" → "its defences"
- "more than 400 of them headed" → "over 400 headed"
- "a record claim that could not be independently verified" →
  "a record claim unverified"
- "still awaits Moscow's reply" → "awaits Moscow's reply"

### Facts preserved
Every verified number and attribution is unchanged: 1,246 claimed,
400+ toward Moscow ("over 400"), 162 launched, 141 shot down or
suppressed, Black Sea ceasefire offer awaiting Moscow's reply. "Over
400" is the same quantity claim as "more than 400"; "unverified"
preserves the "could not be independently verified" status, and the
claim remains attributed to Moscow ("Moscow says ... a record claim").

Wrap was computed with the page's own `wrap_text` logic before editing
(9 → 7 lines) and confirmed by the rendered output.

## 2. Coordinator decision — Defect 2 (footer market figures): NOT fixed, by design

TEST-REPORT.md §5.2 noted the footer omits the market figures the PLAN
design specifies (S&P +1.6%, Nasdaq +2.31%, gold +3.75%, Brent -3.98%).

**Decision (coordinator): do NOT add market numbers to the footer.**
28 November 2026 is a Saturday and US markets do not trade on
Saturdays, so figures labelled as that day's close would misdate.
The footer stays as built: Germany passes 556bn euro budget, Spain
votes Sunday 29 November, Peru helicopter crash kills eight. No code
change was made for this defect; PLAN.md should be corrected to match
rather than the code being changed to match PLAN.md.

## 3. Re-verification

### Determinism — two runs
- Run 1: `MAKEFUN_OUTPUT_DIR=/tmp/newsimage28-rev1` →
  `wrote /tmp/newsimage28-rev1/entry.png (1024x1024, 40967 bytes)`
- Run 2: `MAKEFUN_OUTPUT_DIR=/tmp/newsimage28-rev2` →
  `wrote /tmp/newsimage28-rev2/entry.png (1024x1024, 40967 bytes)`
- sha256 run 1: `b64684aa121ebb9cd34e812bbe7dc73f3ba8881e9f6c656d8a66efc042cffe60`
- sha256 run 2: `b64684aa121ebb9cd34e812bbe7dc73f3ba8881e9f6c656d8a66efc042cffe60`
- **Result: BYTE-IDENTICAL — determinism PASS.** (Hash differs from
  turn 3's `5f1bd60a...` only because the body text changed, as intended.)

### Dimensions / size
- 1024 x 1024 (IHDR-verified) — PASS
- 40,967 bytes ≤ 1,048,576 (1 MiB) — PASS

### Visual inspection (rendered /tmp/newsimage28-rev1/entry.png)
- **Defect 1 FIXED:** the drone-war body now ends "OFFER AWAITS
  MOSCOW'S REPLY." at y≈736, with clear daylight (24 px) between its
  last line and the y=760 divider; the "ELSEWHERE TODAY" kicker at
  y=772 is uncrowded. No line is struck through by any rule.
- **No regression:** Libya column unchanged (ends ~y=736, same as
  before); lead story, figures box, illustration + caption, briefs row
  (tallest brief ends ~y=910, clear of the y=932 rule), and footer
  strip all read exactly as in turn 3; all text legible, nothing
  touches the page edge or the outer frame.

## 4. Files changed
- `main.py` — drone-war body string only (5 lines of the string literal).
- `REVISE.md` — this file.
- Nothing committed.
