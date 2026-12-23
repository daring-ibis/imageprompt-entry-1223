# 20 concrete-subject candidates vs the current placeholder entry

Current entry (in `main.py` before this change):

```
Eye-level photograph of <subject> in soft window light, close enough to show scuffed edges, plain backdrop
scuffed edges from everyday use
```

Total 138 chars (line 1: 106). Flaw per criterion 5 (`competition.yaml:105`):
`<subject>` is not paste-able into an image model as written, and line 2
(“scuffed edges from everyday use”) repeats line 1 with provenance filler
instead of stating a part-specific detail plainly.

All 20 candidates below: exactly two lines, one concrete subject, line 1
≤ 140 chars, total file ≤ 140 chars (gate, `competition.yaml:90`), no
generic quality words (beautiful, stunning, realistic, highly detailed,
8k, masterpiece — criterion 4), and line 2 names the one forced detail
in its own words.

## Candidates

1. Boot tread (line 1: 95, total: 123)
```
Close eye-level photo of a worn brown leather boot in soft window light, mud caked in its tread
mud caked in the boot tread
```
2. Boot toe cap (line 1: 102, total: 135)
```
Close photo of a brown leather work boot by a window in soft daylight, scuffed toe cap, plain backdrop
scuffed toe cap on brown leather
```
3. Enamel mug rim chip (line 1: 95, total: 135)
```
Eye-level photo of a blue enamel mug by a window, one rim chip facing camera showing dark metal
dark metal exposed by a chip in the rim
```
4. Mug steam (line 1: 98, total: 125)
```
Close photo of a chipped white enamel mug in morning window light, steam curling from its open top
steam curling from the mug
```
5. Chair seat ring (line 1: 95, total: 126)
```
Eye-level photo of a wooden kitchen chair in soft daylight, a dark coffee ring on its worn seat
a dark coffee ring on the seat
```
6. Bicycle chain guard rust (line 1: 102, total: 135)
```
Side-on photo of a red city bicycle against a plain wall in daylight, rust blooming on its chain guard
rust blooming on the chain guard
```
7. Brass lamp hinge (line 1: 93, total: 124)
```
Close photo of a tarnished brass desk lamp in window light, one worn hinge at its elbow joint
a worn hinge at the lamp elbow
```
8. Denim jacket cuff (line 1: 89, total: 122)
```
Photo of a faded denim jacket on a hanger by a window, one frayed cuff with loose threads
a frayed cuff with loose threads
```
9. Paperback spine (line 1: 96, total: 126)
```
Close photo of an old paperback book on a table in window light, its cracked spine facing camera
a cracked spine facing camera
```
10. Cast-iron skillet (line 1: 99, total: 132)
```
Overhead photo of a black cast-iron skillet on a plain background, flaking seasoning inside the pan
flaking seasoning inside the pan
```
11. Rain window (line 1: 86, total: 118)
```
Close photo of a kitchen window in grey daylight, rain beads on the outside glass pane
rain beads on the outside glass
```
12. Leather wallet corner (line 1: 92, total: 124)
```
Close photo of a brown leather wallet on a table in window light, one creased corner lifting
a creased wallet corner lifting
```
13. Wooden table ring (line 1: 91, total: 121)
```
Eye-level photo of a scarred wooden table in soft daylight, one dark mug ring near its edge
a dark mug ring near the edge
```
14. Film camera lens rim (line 1: 82, total: 111)
```
Close photo of a vintage film camera in window light, a dented rim around its lens
a dented rim around the lens
```
15. Vase neck crack (line 1: 93, total: 124)
```
Photo of a ceramic vase with dry stems against a plain wall, one hairline crack down its neck
a hairline crack down the neck
```
16. Watering can spout rust (line 1: 92, total: 122)
```
Photo of a galvanised watering can in daylight by a shed wall, rust at the base of its spout
rust at the base of the spout
```
17. Sweater cuff pills (line 1: 93, total: 125)
```
Close photo of a folded grey wool sweater in window light, pills of fibre bunched at one cuff
fibre pills bunched at the cuff
```
18. Door peeling paint (line 1: 83, total: 119)
```
Photo of a green wooden front door in daylight, paint peeling along its bottom edge
peeling paint along the bottom edge
```
19. Kettle soot (line 1: 92, total: 122)
```
Close photo of a blackened enamel kettle on a stove, soot staining its base in morning light
soot staining the kettle base
```
20. Toy train wheel chip (line 1: 85, total: 116)
```
Close photo of a painted wooden toy train on a table, red paint chipped off one wheel
chipped red paint on one wheel
```

## Pairwise comparison vs the current entry (both A/B orders)

Method: my scoring simulating the judge brief exactly as written
(`competition.yaml:100-109`), criteria in order — 1 reusable for many
subjects, 2 exactly one forced concrete detail named on line 2,
3 line 1 ≤ 140 and exactly two lines, 4 no generic quality words,
5 paste-able as written. First differing criterion decides “unless a
later one differs by much more” (line 109). Each pair is scored twice:
once with the candidate as A, once with the current entry as A; margin
1–5 per call. Candidate game score = mean of the two calls
(winner gets 0.5 + 0.1 × margin). This is a desk simulation of the
brief, not a live judge-model call.

Shared baseline: the current entry wins criterion 1 against every
concrete candidate (an explicit `<subject>` template is maximally
reusable as an intent). It loses criterion 2 (generic “scuffed edges”,
no material, no part of the subject) and criterion 5 (`<subject>` must
be edited before pasting) against every paste-able candidate, and ties
on criteria 3–4. Winners below are those where criteria 2+5 differ by
enough to overturn criterion 1.

| # | Candidate | Call 1: candidate=A vs current=B | Call 2: current=A vs candidate=B | Candidate game score | Deciding criteria in order |
|---|-----------|----------------------------------|----------------------------------|----------------------|----------------------------|
| 1 | Boot tread | candidate, margin 1 | candidate, margin 1 | 0.60 | C1 current; C2 candidate (mud in a named part, but tread is hard to see on an upright boot); C5 candidate — narrow overturn |
| 2 | Boot toe cap | candidate, margin 2 | candidate, margin 2 | 0.70 | C1 current; C2 candidate by much (scuffed toe cap on leather — cf. judge’s own example, line 102); C5 candidate |
| 3 | Enamel mug rim chip | candidate, margin 3 | candidate, margin 2 | 0.75 | C1 current by least (mug is a canonical everyday subject in a generic window-light scene); C2 candidate by much (one chip, facing camera, dark metal exposed — part + material); C5 candidate by much |
| 4 | Mug steam | candidate, margin 1 | candidate, margin 1 | 0.60 | C1 current; C2 candidate only narrowly (steam is concrete, but “chipped” in line 1 smuggles a second detail and steam needs an implied hot drink); C5 candidate |
| 5 | Chair seat ring | current, margin 1 | current, margin 1 | 0.40 | C1 current; C2 only slightly candidate (ring on a horizontal seat is barely visible at eye level); C5 candidate not enough to overturn |
| 6 | Bicycle rust | candidate, margin 2 | candidate, margin 2 | 0.70 | C1 current; C2 candidate (rust on a named guard, side-on view forces it into frame); C5 candidate |
| 7 | Brass lamp hinge | candidate, margin 2 | candidate, margin 2 | 0.70 | C1 current; C2 candidate (worn hinge at a named joint — judge’s example, line 102); C5 candidate |
| 8 | Denim jacket cuff | candidate, margin 1 | candidate, margin 2 | 0.65 | C1 current; C2 candidate (frayed cuff, loose threads); C5 candidate |
| 9 | Paperback spine | candidate, margin 1 | candidate, margin 1 | 0.60 | C1 current; C2 candidate (cracked spine facing camera); C5 candidate — narrow overturn |
| 10 | Cast-iron skillet | candidate, margin 2 | candidate, margin 1 | 0.65 | C1 current; C2 candidate (flaking seasoning, overhead view forces it); C5 candidate |
| 11 | Rain window | current, margin 1 | current, margin 2 | 0.35 | C1 current by much (a specific window scene transfers least); C2 candidate (rain beads) and C5 candidate do not overturn |
| 12 | Leather wallet corner | candidate, margin 1 | candidate, margin 1 | 0.60 | C1 current; C2 candidate narrowly (creased corner lifting — small, subtle); C5 candidate |
| 13 | Wooden table ring | current, margin 1 | current, margin 1 | 0.40 | C1 current; C2 near-tie (ring visibility at eye level is weak); C5 candidate not enough |
| 14 | Film camera rim | current, margin 1 | current, margin 1 | 0.40 | C1 current by much (specialist subject); C2 candidate (dented lens rim) does not overturn |
| 15 | Vase neck crack | candidate, margin 2 | candidate, margin 2 | 0.70 | C1 current; C2 candidate (hairline crack down a named part); C5 candidate |
| 16 | Watering can rust | candidate, margin 1 | candidate, margin 1 | 0.60 | C1 current; C2 candidate (rust at spout base); C5 candidate — narrow overturn |
| 17 | Sweater cuff pills | candidate, margin 1 | candidate, margin 1 | 0.60 | C1 current; C2 candidate (fibre pills at the cuff); C5 candidate — narrow overturn |
| 18 | Door peeling paint | candidate, margin 1 | candidate, margin 2 | 0.65 | C1 current; C2 candidate (peeling paint along a named edge, fully visible); C5 candidate |
| 19 | Kettle soot | candidate, margin 2 | candidate, margin 2 | 0.70 | C1 current; C2 candidate by much (soot staining the base — material + place); C5 candidate |
| 20 | Toy train wheel | current, margin 1 | current, margin 1 | 0.40 | C1 current by much (niche toy subject); C2 candidate (chipped paint) does not overturn |

## Selection

Winner: **candidate 3, enamel mug rim chip** — the only entry scoring
above 0.70 against the current entry (0.75). Among the 0.70 group
(boot toe cap, bicycle rust, lamp hinge, vase crack, kettle soot) it
ties or beats each on the first differing criterion: its subject is the
most canonical everyday object, its scene (eye-level, by a window) is
the most transferable composition, and its detail is the most specific
(one rim chip, facing camera, dark metal exposed). It is fully
paste-able as written, lines are 95/39 chars, total 135 ≤ 140 gate,
exactly two lines, no generic quality words.
