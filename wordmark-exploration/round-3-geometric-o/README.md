# Round 3: Signatur Geometric O, four refinement passes

Exploration only. The production logo, the website and the deployed version are not changed.

| Folder | Version |
|---|---|
| `p0-current/` | Signatur Geometric O Refined from round 2, unchanged, for comparison |
| `p1-refined-subtle/` | Signatur's own letters with the geometric O. No ht join, O overshoot corrected, rule-based spacing, teal i dot |
| `p2-stronger-geometric/` | Every letter rebuilt from the O's construction (squircle curves k 0.80, pen 127/102) |
| `p3-authoritative/` | Same system, heavier (142/112), softer curves (k 0.68), more diagonal S spine, more air |
| `p4-combined/` | **Recommended.** Pen 132/106, curves k 0.74 (O stays 0.80), natural S with a slightly diagonal spine |

Each folder has `wordmark-light/dark.svg`, `lockup-light/dark.svg` (with the official symbol, unchanged), `guides.svg` (on baseline, x-height and cap-height lines) and `letters.svg` (each letter separately, for inspection).

## Construction principles, taken from the O

1. **One pen.** Each letter is a skeleton stroked with the O's pen: verticals 127 units, horizontals 102.
2. **Squircle curves.**
3. **Parallel contours.** Each counter follows the shape of the letter's outside.
4. **Square-cut terminals.**
5. **Small overshoot**, because squircles are flat at their edges.

The generator is in `../_source/`: `geo.py` holds the letters and `round3.py` builds the passes.
