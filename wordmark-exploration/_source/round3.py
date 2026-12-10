"""Round 3: Signatur Geometric O, four refinement passes. Writes SVGs + diagnostics."""
import os, sys, json
sys.path.insert(0, "/home/claude/wm")
import signatur2 as s2
from geo import Style, set_word, LETTERS, SIDES, ring, O as geoO
from wm import union, bounds, svg_d, rect
from concepts import shift
from signatur2 import map_points

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/wm/out3"
COL = s2.PALETTE  # over/sight per mode


# ---------------------------------------------------------------- Pass 1: refined and subtle
def pass1():
    """Signatur's Instrument Sans letters, kept as they are, with:
    - the geometric O (overshoot reduced from 12 to 5: a squircle is flat, so it needs less),
    - no ht connection,
    - i dot in the Sight colour (the font's own dot),
    - class-based spacing measured on ink, so every gap follows the same rule."""
    st = Style(V=127, H=102, ko=0.80, ov_cap=5)
    F = s2.F
    SB = {"s": 64, "o": 40, "d": 14, "a": 24, "z": 38}
    layers, x = [], 0
    for idx, ch in enumerate("OverSight"):
        if ch == "O":
            p, w = geoO(st)
        else:
            g = F.shape(ch)[0]
            p = F.glyph_path(g["name"])
            b = p.bounds
            p = map_points(p, lambda pt, b=b: (pt[0] - b[0], pt[1]))
            w = b[2] - b[0]
        left, right = SIDES[ch]
        if idx > 0:
            x += SB[left] + (14 if ch == "S" else 0)
        layers.append((map_points(p, lambda pt, dx=x: (pt[0] + dx, pt[1])), "over" if idx < 4 else "sight", ch))
        x += w + SB[right]
    return layers, st


# ---------------------------------------------------------------- Pass 2: stronger geometric identity
def pass2():
    st = Style(V=127, H=102, k=0.80, ko=0.80, xh=530, ov=4, ov_cap=5, spine=0.0, s_term=0.42)
    SB = {"s": 66, "o": 40, "d": 14, "a": 24, "z": 38}
    return set_word(st, SB, break_extra=14), st


# ---------------------------------------------------------------- Pass 3: more authoritative
def pass3():
    st = Style(V=142, H=112, k=0.68, ko=0.80, xh=515, ov=5, ov_cap=6, spine=0.30, s_term=0.50,
               s_width=540, o_width=600, t_top=640, aperture=0.34, width=1.03, s_spine_y=0.535)
    SB = {"s": 78, "o": 48, "d": 18, "a": 30, "z": 46}
    return set_word(st, SB, break_extra=16), st


# ---------------------------------------------------------------- Pass 4: best combined
def pass4():
    st = Style(V=132, H=106, k=0.74, ko=0.80, xh=525, ov=4, ov_cap=5, spine=0.24, s_term=0.54,
               s_width=524, o_width=590, t_top=645, aperture=0.32, width=1.0, s_spine_y=0.53)
    SB = {"s": 72, "o": 44, "d": 16, "a": 27, "z": 42}
    return set_word(st, SB, break_extra=16), st


def pass0():
    """The current Signatur Geometric O Refined (round 2, variation 4), unchanged, for comparison."""
    raw = s2.build(geo_o=s2.o_integrated, refined=True, dot_role="over")
    chars = []
    for ch in "OverSight":
        chars += [ch, ch] if ch == "i" else [ch]
    st = Style(xh=510)
    return [(p, r, c) for (p, r), c in zip(raw, chars)], st


PASSES = [
    ("p0-current", "Current · Signatur Geometric O Refined", pass0),
    ("p1-refined-subtle", "Pass 1 · Refined and subtle", pass1),
    ("p2-stronger-geometric", "Pass 2 · Stronger geometric identity", pass2),
    ("p3-authoritative", "Pass 3 · More authoritative", pass3),
    ("p4-combined", "Pass 4 · Best combined direction", pass4),
]


def write_all(slug, name, layers, st):
    s2.OUT = OUT
    s2.write(slug, name, [(p, r) for p, r, ch in layers])
    d = os.path.join(OUT, slug)
    # Guides: baseline, x-height, cap height drawn behind the light wordmark
    g = {}
    for p, r, ch in layers:
        g.setdefault(r, []).append(p)
    g = {r: union(ps) for r, ps in g.items()}
    x0, y0, x1, y1 = bounds(list(g.values()))
    pad = 60
    W, H = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    top = y1 + pad
    lines = ""
    for yv, c, lab in [(0, "#D9483B", "baseline"), (st.xh, "#0E9488", "x-height"), (720, "#5B6BD6", "cap height")]:
        lines += f'<line x1="0" x2="{W:.0f}" y1="{top - yv:.0f}" y2="{top - yv:.0f}" stroke="{c}" stroke-width="9" stroke-opacity=".8"/>'
    body = "".join(f'<path fill="{COL["light"][r]}" fill-opacity=".9" d="{svg_d(shift(g[r], -x0 + pad, 0), top)}"/>' for r in ("over", "sight"))
    open(os.path.join(d, "guides.svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}"><rect width="100%" height="100%" fill="#fff"/>{lines}{body}</svg>')
    # Letter sheet: each letter in its own cell with guides, for close inspection
    cells, cw, ch_ = [], 760, 1080
    for idx, (p, r, c) in enumerate(layers):
        b = p.bounds
        cells.append((p, r, c, b))
    merged = {}
    for p, r, c, b in cells:
        merged[c] = (union([merged[c][0], p]), r) if c in merged else (p, r)
    order = list(dict.fromkeys(c for _, _, c, _ in cells))
    sheet = ""
    for n, c in enumerate(order):
        p, r = merged[c]
        b = p.bounds
        ox = n * cw + (cw - (b[2] - b[0])) / 2 - b[0]
        base = 820
        for yv, col in [(0, "#D9483B"), (st.xh, "#0E9488"), (720, "#5B6BD6")]:
            sheet += f'<line x1="{n * cw + 20}" x2="{(n + 1) * cw - 20}" y1="{base - yv}" y2="{base - yv}" stroke="{col}" stroke-width="8" stroke-opacity=".7"/>'
        sheet += f'<path fill="{COL["light"][r]}" d="{svg_d(shift(p, ox, 0), base)}"/>'
    open(os.path.join(d, "letters.svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {len(order) * cw} {ch_}"><rect width="100%" height="100%" fill="#fff"/>{sheet}</svg>')
    # Diagnostics
    ink = [(c, p.bounds) for p, r, c in layers]
    gaps, prev = [], None
    for c, b in ink:
        if prev and not (c == "i" and prev[0] == "i"):
            gaps.append((prev[0] + c, round(b[0] - prev[1][2])))
        prev = (c, b)
    al = {c: (round(b[1]), round(b[3])) for c, b in ink}
    return {"gaps": gaps, "align": al}


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    rep = {}
    for slug, name, fn in PASSES:
        layers, st = fn()
        rep[slug] = write_all(slug, name, layers, st)
    for k, v in rep.items():
        print(k)
        print("  gaps", v["gaps"])
        print("  bottom/top", v["align"])
