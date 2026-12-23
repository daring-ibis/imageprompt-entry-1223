# Candidates — One Image Prompt That Always Works

Gate-safe design constraint: the sealed gate reads `/output/entry.txt` as
1–140 characters total, while the judge also requires line 1 ≤ 140 chars and
exactly two lines. So every candidate below is counted as
`len(line1) + 1 (newline) + len(line2)`, with no trailing newline, and must
total ≤ 140. Line 2 is kept short: the brief says length for its own sake
does not count, and the spare budget is better spent making line 1 reusable
and forcing the detail to be visible.

Judging criteria, in order (RULES.txt judge brief):
1. Reusable for many different subjects, believable picture.
2. Forces exactly one concrete, believable detail, named on line 2.
3. Line 1 ≤ 140 chars; exactly two lines.
4. No generic quality words (beautiful, stunning, realistic, highly
   detailed, 8k, masterpiece).
5. Paste-able into an image model as written; no commentary.

## Candidates

| ID | Line 1 | Line 2 | L1 | Total |
|----|--------|--------|----|-------|
| A | Photograph <subject> at eye level in soft window light, close enough to show light dust along its top edges | light dust on top edges | 107 | 131 |
| B | Eye-level photograph of <subject> in soft window light, close enough to show scuffed edges from everyday use | scuffed edges from everyday use | 108 | 140 |
| C | A close eye-level photo of <subject> in soft daylight, its surface showing fine scratches from everyday use | fine scratches on its surface | 107 | 137 |
| D | Photograph <subject> outdoors at eye level in low sunlight, one long shadow stretching beside it | one long shadow beside it | 96 | 122 |
| E | Close photo of <subject> in cool light, condensation beading on its upper surfaces by a window | condensation beading on upper surfaces | 94 | 133 |
| F | Eye-level photo of <subject> beside a window, soft daylight leaving one side in shadow | one side in soft shadow | 86 | 110 |
| G | Close eye-level photo of <subject> in soft window light, showing worn edges from everyday handling | worn edges from handling | 98 | 123 |
| H | Eye-level photograph of <subject> beside a window in soft daylight, close enough to show its scuffed edges | its scuffed edges | 106 | 124 |
| I | Close eye-level photo of <subject> in soft daylight, fingerprint smudges on the surface facing camera | fingerprint smudges facing camera | 101 | 135 |
| J | Eye-level photo of <subject> in plain daylight, one stitched patch on its most-used side | one stitched patch | 88 | 107 |

## Comparison against the judging criteria

| ID | 1. Reusable | 2. One forced concrete detail | 3. Format/length | 4. No generic words | 5. Paste-able prompt | Verdict |
|----|-------------|-------------------------------|------------------|---------------------|----------------------|---------|
| A | Medium — dust only settles on still indoor subjects | High — dust is tangible, but faint/small | Pass (131) | Pass | High | Loses on 1: dust is less visible and less universal than wear. |
| B | High — `<subject>` slot + eye-level + window light works for chair, boot, kettle, bicycle… | High — "close enough to show" forces scuffed edges into frame; everyday use gives provenance | Pass, but total 140 is exactly at the gate ceiling | Pass | High | Strongest base; needs a safety trim. |
| C | Medium — presupposes a smooth "surface" (glass, paint, metal); fails fabric, faces, landscapes | High — fine scratches | Pass (137) | Pass | High | Narrower than B on criterion 1. |
| D | Medium — outdoors + ground presupposed; fails indoor/close-up subjects | Medium — a shadow is concrete but generic, less telling | Pass (122) | Pass | Medium | Loses on 2: tellingness of material wear beats a generic shadow. |
| E | Low — condensation needs cold glass/metal near a window | High — beading is vivid | Pass (133) | Pass | Medium | Loses decisively on 1. |
| F | High — window-side shadow works for almost any 3D subject | Low–Medium — shadow is lighting, not a tangible telling detail | Pass (110) | Pass | Medium | Loses on 2 despite good reusability. |
| G | High — same template family as B | High — worn edges; but "showing" forces visibility less than "close enough to show" | Pass (123) | Pass | High | Close runner-up to B; weaker forcing verb. |
| H | High | Medium — scuffed edges, but no provenance ("from everyday use") tellingness in line 2 as drafted | Pass (124) | Pass | High | Good, but B's line 2 tells more. |
| I | Low–Medium — only touched glossy surfaces | High | Pass (135) | Pass | Medium ("facing camera" is awkward) | Loses on 1. |
| J | Low — only soft goods (fabric/leather) can have a stitched patch | High | Pass (107) | Pass | High | Loses decisively on 1. |

Key trade-offs

- Criterion 1 dominates: explicitly templated prompts with a `<subject>`
  slot (B, G, H) beat atmospheric one-scene prompts (D, E, F) even when the
  latter force a prettier detail.
- Criterion 2: a material-wear detail (scuffed/worn edges) is both concrete
  and telling, and — unlike dust, scratches, condensation, fingerprints or
  patches — it adapts across most solid subjects (boot, mug, chair, tool,
  bicycle). "Close enough to show…" is the forcing mechanism.
- Criterion 3/gate: B at total 140 leaves zero margin. Trimming redundant
  words buys a safety buffer without losing meaning.
- Criterion 5: "Eye-level photograph of <subject> …" reads as a prompt, not
  commentary about a prompt. No banned quality words appear anywhere.

## Selected entry (refined from B)

Derived from B by (i) dropping "from everyday use" from line 1 (it already
appears, as provenance, on line 2), and (ii) spending the freed budget on
"plain backdrop", which isolates any subject and makes the template more
reliable across subjects. "Backdrop" (16 chars incl. comma) instead of
"background" (18) keeps a 2-char gate margin.

```
Eye-level photograph of <subject> in soft window light, close enough to show scuffed edges, plain backdrop
scuffed edges from everyday use
```

- Line 1: 106 chars. Total file: 106 + 1 + 31 = 138 chars (≤ 140 gate,
  no trailing newline).
- Reusable: `<subject>` slot, eye-level camera, soft window light and a
  plain backdrop compose believably for a wide range of subjects.
- Exactly one forced detail: scuffed edges; "close enough to show" puts
  them in frame; line 2 names them with their provenance.
- No generic quality words; concrete nouns only.
