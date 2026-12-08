"""Signatur refinement round: four variations with the "Over" navy / "Sight" teal split."""
import glob, json, os, sys
sys.path.insert(0, "/home/claude/wm")
from wm import *
from concepts import symbol_svg, shift, fontpath
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.basePen import BasePen

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/wm/out2"

# Brand palette (logo manual). Matches Lars's reference: Over #18202C ~ navy, Sight #387470 ~ deep teal.
PALETTE = {
    "light": {"over": "#1D2940", "sight": "#3F7F76", "bg": "#FFFFFF"},
    "dark":  {"over": "#F4F3EF", "sight": "#66ABA0", "bg": "#101B30"},
}

F = Font(fontpath("instrument-sans", "standard"), {"wght": 600, "wdth": 90})
CAP, XH = F.cap, F.xh           # 720, 510
STEM, HAIR = 127, 102           # measured: O vertical stroke / O horizontal stroke


# ------------------------------------------------------------ shape helpers
def squircle(x0, y0, x1, y1, k):
    """Continuous-curvature rounded square: 4 cubics, k=0.5523 is a circle, ~0.85 a squircle."""
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    p = pathops.Path()
    p.moveTo(cx, y1)
    p.cubicTo(cx + rx * k, y1, x1, cy + ry * k, x1, cy)
    p.cubicTo(x1, cy - ry * k, cx + rx * k, y0, cx, y0)
    p.cubicTo(cx - rx * k, y0, x0, cy - ry * k, x0, cy)
    p.cubicTo(x0, cy + ry * k, cx - rx * k, y1, cx, y1)
    p.close()
    return p


class _MapPen(BasePen):
    """Applies a point function to every point (used for the shortened g descender)."""
    def __init__(self, out, fn):
        super().__init__(None); self.o, self.fn = out, fn
    def _moveTo(self, p): self.o.moveTo(self.fn(p))
    def _lineTo(self, p): self.o.lineTo(self.fn(p))
    def _curveToOne(self, a, b, c): self.o.curveTo(self.fn(a), self.fn(b), self.fn(c))
    def _qCurveToOne(self, a, b): self.o.qCurveTo(self.fn(a), self.fn(b))
    def _closePath(self): self.o.closePath()
    def _endPath(self): self.o.endPath()


def map_points(path, fn):
    out = pathops.Path(); rec = RecordingPen(); path.draw(rec)
    rec.replay(_MapPen(out.getPen(), fn)); return out


# ------------------------------------------------------------ the O options
def o_struktur(x):
    """Struktur's O (circular-corner rounded square), rebuilt at Signatur's size and stroke."""
    x0, x1 = x + 35, x + 646
    r = 0.30 * CAP
    outer = rrect(x0, -10, x1, CAP + 10, r)
    inner = rrect(x0 + STEM, -10 + HAIR, x1 - STEM, CAP + 10 - HAIR, r - STEM * 0.82)
    return diff(outer, inner), 681


def o_integrated(x):
    """Refined geometric O: one squircle centreline stroked with an even pen, then stretched so the
    sides get Signatur's vertical weight (127) and top/bottom its horizontal weight (102).
    Inner and outer contours stay parallel, so the counter is the same shape as the outside."""
    w, over = 584, 12
    x0, x1 = x + 40, x + 40 + w
    y0, y1 = -over, CAP + over
    s = HAIR / STEM                                   # horizontal squash factor before stroking
    cx0, cx1 = (x0 + STEM / 2) * s, (x1 - STEM / 2) * s
    cy0, cy1 = y0 + HAIR / 2, y1 - HAIR / 2
    centre = squircle(cx0, cy0, cx1, cy1, 0.80)
    centre.stroke(HAIR, pathops.LineCap.BUTT_CAP, pathops.LineJoin.ROUND_JOIN, 4)
    ring = map_points(centre, lambda pt: (pt[0] / s, pt[1]))
    ring.simplify()
    return ring, w + 72


# ------------------------------------------------------------ builders
def build(geo_o=None, refined=False, dot_role="sight"):
    text = "OverSight"
    kern = {"ht": -46}
    if refined:
        kern.update({"Ov": -14, "rS": 14, "Si": -6, "gh": -6})
    tracking = -4
    layers, x, st = [], 0, {}
    for i, g in enumerate(F.shape(text)):
        ch = g["char"]
        if i > 0:
            x += kern.get(text[i - 1] + ch, 0)
        role = "over" if i < 4 else "sight"
        adv = g["adv"]
        p = F.glyph_path(g["name"], dx=x)

        if ch == "O" and geo_o:
            p, adv = geo_o(x)

        elif ch == "i":
            stem = intersect(p, rect(-5000, -5000, 5000, XH + 40))
            dot = diff(p, rect(-5000, -5000, 5000, XH + 40))
            bx0, by0, bx1, by1 = dot.bounds
            cx = (bx0 + bx1) / 2
            if refined:
                s = 124                       # = the i's stem width: the dot is a "piece" of the stem
                top = CAP                     # dot aligns with the cap line, like S and h
                sq = (squircle(cx - s / 2, top - s, cx + s / 2, top, 0.86) if geo_o
                      else rrect(cx - s / 2, top - s, cx + s / 2, top, s * 0.28))
            else:
                s = (bx1 - bx0) * 1.06; cy = (by0 + by1) / 2
                sq = rrect(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, s * 0.28)
            layers += [(stem, role), (sq, dot_role)]
            x += adv + tracking
            continue

        elif ch == "g" and refined:
            # descender shortened 14%: a more compact word that sits better beside the symbol
            p = map_points(p, lambda pt: (pt[0], pt[1] * 0.86 if pt[1] < 0 else pt[1]))

        elif ch == "h":
            st["h_right"] = p.bounds[2]

        elif ch == "t":
            tx = p.bounds[0]
            y0, y1 = 414, 510                 # t crossbar (measured)
            hx = st["h_right"] - 34
            br = pathops.Path()
            if refined:
                # tapered join: full crossbar weight at the t, thinning into the h shoulder
                br.moveTo(hx, y1); br.lineTo(tx + 20, y1); br.lineTo(tx + 20, y0)
                br.cubicTo(tx - 10, y0, hx + 30, y1 - 58, hx, y1 - 58)
                br.close()
            else:
                br = rect(hx - 6, y0, tx + 20, y1)
            p = union([p, br])

        layers.append((p, role))
        x += adv + tracking
    return layers


VARIANTS = [
    ("05-signatur-original", "Signatur Original",
     "The round-1 Signatur, unchanged, with the new colour split.",
     lambda: build()),
    ("06-signatur-geometric-o", "Signatur Geometric O",
     "Signatur with Struktur's rounded-square O, rebuilt at Signatur's size and stroke weight.",
     lambda: build(geo_o=o_struktur)),
    ("07-signatur-refined", "Signatur Refined",
     "Hand-tuned letterforms and spacing: tapered ht join, cap-aligned square dot, shorter g, optical kerning.",
     lambda: build(refined=True, dot_role="over")),
    ("08-signatur-geometric-o-refined", "Signatur Geometric O Refined",
     "Geometric O redrawn as a squircle with the typeface's own stroke contrast, plus every refinement from 07.",
     lambda: build(geo_o=o_integrated, refined=True, dot_role="over")),
]


def write(slug, name, layers):
    d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
    groups = {}
    for p, r in layers:
        groups.setdefault(r, []).append(p)
    groups = {r: union(ps) for r, ps in groups.items()}
    x0, y0, x1, y1 = bounds(list(groups.values()))
    W, H = x1 - x0, y1 - y0
    for mode, pal in PALETTE.items():
        def paths(dx, top):
            # draw order: over, sight, then the dot on top
            return "".join(f'<path fill="{pal[r]}" d="{svg_d(shift(groups[r], dx, 0), top)}"/>'
                           for r in ("over", "sight") if r in groups)
        open(os.path.join(d, f"wordmark-{mode}.svg"), "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="OverSight">'
            f'<title>OverSight – {name} ({mode})</title>{paths(-x0, y1)}</svg>')
        inner, vb = symbol_svg(mode)
        sym_h = 1.3 * CAP; sym_w = sym_h * vb[2] / vb[3]; gap = 0.28 * sym_h
        top = max(y1, CAP / 2 + sym_h / 2); bottom = min(y0, CAP / 2 - sym_h / 2)
        sym_y = top - (CAP / 2 + sym_h / 2)
        open(os.path.join(d, f"lockup-{mode}.svg"), "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {sym_w + gap + W:.0f} {top - bottom:.0f}" role="img" aria-label="OverSight">'
            f'<title>OverSight – {name} lockup ({mode})</title>'
            f'<svg x="0" y="{sym_y:.1f}" width="{sym_w:.1f}" height="{sym_h:.1f}" viewBox="{" ".join(str(v) for v in vb)}">{inner}</svg>'
            f'{paths(sym_w + gap - x0, top)}</svg>')


if __name__ == "__main__":
    for slug, name, desc, fn in VARIANTS:
        write(slug, name, fn())
    print("ok")
