"""OverSight custom letterforms, built from the principles of the geometric O.

Principles taken from the O (Signatur Geometric O Refined):
  1. One pen for everything: a skeleton is drawn, squashed horizontally, stroked with an even pen of
     weight H, then stretched back. Verticals come out at V, horizontals at H, diagonals in between.
     This is the O's stroke contrast (127 / 102), applied to every letter.
  2. Squircle curves: quarter curves use long handles (k), the O's "rounded square" geometry.
  3. Parallel contours: because every letter is a stroked skeleton, counters follow outsides.
  4. Flat, square terminals: open strokes end with straight cuts (horizontal or vertical).
  5. Small overshoot: squircles are flat at the extremes, so they need far less overshoot than circles.
"""
import pathops
from wm import union, diff, intersect, rect
from signatur2 import squircle, map_points


class Style:
    def __init__(self, V=127, H=102, k=0.80, ko=0.80, cap=720, xh=530, desc=190, ov=4, ov_cap=5,
                 width=1.0, o_width=584, s_width=516, s_spine_y=0.53, s_term=0.46, spine=0.0, t_top=650,
                 aperture=0.30, lw=None, name=""):
        self.V, self.H, self.k, self.ko = V, H, k, ko
        self.cap, self.xh, self.desc, self.ov, self.ov_cap = cap, xh, desc, ov, ov_cap
        self.w, self.o_width, self.s_width, self.s_spine_y, self.s_term, self.spine = width, o_width, s_width, s_spine_y, s_term, spine
        # lowercase widths (ink), proportioned to the O rather than to a square
        self.lw = {"v": 480, "e": 450, "r": 300, "g": 455, "h": 440, "t": 290}
        if lw: self.lw.update(lw)
        self.t_top, self.aperture, self.name = t_top, aperture, name


# ------------------------------------------------------------------ skeleton tools
class Sk:
    """Open skeleton path in real coordinates; stroked with the O's pen."""
    def __init__(self):
        self.segs = []
    def move(self, p): self.segs.append(("M", p)); return self
    def line(self, p): self.segs.append(("L", p)); return self
    def curve(self, c1, c2, p): self.segs.append(("C", c1, c2, p)); return self

    def stroke(self, st, join="miter"):
        s = st.H / st.V
        sq = lambda p: (p[0] * s, p[1])
        path = pathops.Path()
        for seg in self.segs:
            if seg[0] == "M": path.moveTo(*sq(seg[1]))
            elif seg[0] == "L": path.lineTo(*sq(seg[1]))
            else: path.cubicTo(*sq(seg[1]), *sq(seg[2]), *sq(seg[3]))
        j = pathops.LineJoin.MITER_JOIN if join == "miter" else pathops.LineJoin.ROUND_JOIN
        path.stroke(st.H, pathops.LineCap.BUTT_CAP, j, 10)
        out = map_points(path, lambda pt: (pt[0] / s, pt[1]))
        out.simplify()
        return out


def q(sk, p0, p1, k, vertical_first):
    """Quarter curve p0 -> p1. vertical_first: tangent at p0 is vertical (ends horizontal)."""
    if vertical_first:
        sk.curve((p0[0], p0[1] + k * (p1[1] - p0[1])), (p1[0] + k * (p0[0] - p1[0]), p1[1]), p1)
    else:
        sk.curve((p0[0] + k * (p1[0] - p0[0]), p0[1]), (p1[0], p1[1] + k * (p0[1] - p1[1])), p1)
    return sk


def stem(st, x, y0, y1):
    return rect(x, y0, x + st.V, y1)


def ring(st, x0, y0, x1, y1, k):
    """Closed squircle ring with the O's pen (outer box x0..x1, y0..y1)."""
    s = st.H / st.V
    c = squircle((x0 + st.V / 2) * s, y0 + st.H / 2, (x1 - st.V / 2) * s, y1 - st.H / 2, k)
    c.stroke(st.H, pathops.LineCap.BUTT_CAP, pathops.LineJoin.ROUND_JOIN, 4)
    out = map_points(c, lambda pt: (pt[0] / s, pt[1])); out.simplify()
    return out


# ------------------------------------------------------------------ letters
# Each returns (path, advance_ink_width). Paths start at x=0 (left ink edge), sit on baseline y=0.

def O(st):
    w = st.o_width
    return ring(st, 0, -st.ov_cap, w, st.cap + st.ov_cap, st.ko), w


def v(st):
    """Drawn, not stroked: two diagonals whose horizontal weight equals a stem (like the O's sides),
    parallel inner edges, and a flat vertex on the baseline so it stands as firmly as the stems."""
    w = round(st.lw["v"] * st.w)
    top = st.xh
    dw = st.V * 1.08                       # horizontal weight of each diagonal
    fb = st.V * 0.62                       # flat vertex width
    cx = w / 2
    # outer left edge (0,top)->(cx-fb/2,0); inner left edge is the same line shifted right by dw
    slope = (cx - fb / 2) / top            # x change per unit y going down
    # inner edges meet where (dw + slope*(top-y)) == cx  ->  y = top - (cx - dw)/slope
    y_in = top - (cx - dw) / slope
    p = pathops.Path()
    p.moveTo(0, top); p.lineTo(dw, top); p.lineTo(cx, y_in); p.lineTo(w - dw, top); p.lineTo(w, top)
    p.lineTo(cx + fb / 2, 0); p.lineTo(cx - fb / 2, 0); p.close()
    return p, w


def e(st):
    w = round(st.lw["e"] * st.w)
    V, H, xh, ov, k = st.V, st.H, st.xh, st.ov, st.k
    L, R = V / 2, w - V / 2
    T, B = xh + ov - H / 2, -ov + H / 2
    cx = w / 2
    bar = xh * 0.50
    term = B + st.aperture * (bar - B)                       # height of the lower terminal
    sk = Sk().move((R, bar))
    q(sk, (R, bar), (cx, T), k, True)
    q(sk, (cx, T), (L, (T + B) / 2), k, False)
    q(sk, (L, (T + B) / 2), (cx, B), k, True)
    sk.curve((cx + k * (R - cx), B), (R, B + k * (term - B) * 0.6), (R, term))
    bowl = sk.stroke(st)
    crossbar = rect(V * 0.5, bar - H * 0.92 / 2 - H * 0.04, R + V / 2, bar + H * 0.92 / 2)
    return union([bowl, crossbar]), w


def r(st):
    V, H, xh, k = st.V, st.H, st.xh, st.k
    w = round(st.lw["r"] * st.w)
    T = xh + st.ov - H / 2
    join = xh * 0.42
    sk = Sk().move((V / 2, join))
    q(sk, (V / 2, join), (V / 2 + 150 * st.w, T), k, True)
    sk.line((w, T))                                          # flat arm, square vertical cut
    return union([stem(st, 0, 0, xh), sk.stroke(st)]), w


def S(st):
    V, H, cap, k, ov = st.V, st.H, st.cap, st.k, st.ov_cap
    w = round(st.s_width * st.w)
    L, R = V / 2, w - V / 2
    T, B = cap + ov - H / 2, -ov + H / 2
    M = cap * st.s_spine_y                                  # spine slightly above centre: smaller top bowl
    inset = 12 * st.w                                       # top bowl a touch narrower than the bottom
    Lt, Rt = L + inset, R - inset
    cxt, cxb = (Lt + Rt) / 2, w / 2
    t_term = T - st.s_term * (T - M)                        # terminals end on vertical tangents,
    b_term = B + st.s_term * (M - B)                        # cut square, like the r and e
    a = st.spine                                            # 0 = level spine, >0 = more diagonal stress
    sk = Sk().move((Rt, t_term))
    sk.curve((Rt, t_term + k * (T - t_term)), (cxt + k * (Rt - cxt), T), (cxt, T))
    q(sk, (cxt, T), (Lt, (T + M) / 2), k, False)
    sk.curve((Lt, (T + M) / 2 - k * ((T + M) / 2 - M)), (cxt - k * (cxt - Lt) * (1 - a), M + a * 70), (w / 2, M))
    sk.curve((cxb + k * (R - cxb) * (1 - a), M - a * 70), (R, (M + B) / 2 + k * (M - (M + B) / 2)), (R, (M + B) / 2))
    q(sk, (R, (M + B) / 2), (cxb, B), k, True)
    sk.curve((cxb - k * (cxb - L), B), (L, B + k * (b_term - B)), (L, b_term))
    return sk.stroke(st, "round"), w


def i(st):
    V = st.V
    d = V                                                   # dot = one stem square
    dot_top = st.cap                                        # dot sits on the cap line, like O, S and h
    dot = squircle(0, dot_top - d * 0.96, V, dot_top, st.ko)
    return union([stem(st, 0, 0, st.xh), dot]), V


def g(st):
    V, H, xh, k, ov = st.V, st.H, st.xh, st.k, st.ov
    w = round(st.lw["g"] * st.w)
    bowl = ring(st, 0, -ov, w, xh + ov, k)
    D = -st.desc + H / 2
    R = w - V / 2
    sk = Sk().move((R, xh + ov))
    sk.line((R, D + 0.55 * (xh * 0.5)))
    q(sk, (R, D + 0.55 * (xh * 0.5)), (w / 2, D), k, True)
    sk.line((V * 0.55, D))                                  # tail ends with a square vertical cut
    return union([bowl, sk.stroke(st)]), w


def h(st):
    V, H, xh, k = st.V, st.H, st.xh, st.k
    w = round(st.lw["h"] * st.w)
    T = xh + st.ov - H / 2
    join = xh * 0.45
    R = w - V / 2
    cx = (V / 2 + R) / 2 + 12
    sk = Sk().move((V / 2, join))
    q(sk, (V / 2, join), (cx, T), k, True)
    q(sk, (cx, T), (R, xh * 0.50), k, False)
    sk.line((R, 0))
    return union([stem(st, 0, 0, st.cap), sk.stroke(st)]), w


def t(st):
    V, H, xh, k = st.V, st.H, st.xh, st.k
    w = round(st.lw["t"] * st.w)
    sx = 64 * st.w                                          # crossbar overhang left of the stem
    B = -st.ov + H / 2
    cxs = sx + V / 2
    sk = Sk().move((cxs, st.t_top)).line((cxs, B + 150))
    q(sk, (cxs, B + 150), (cxs + 110, B), k, True)
    sk.line((w, B))
    bar = rect(0, xh - H * 0.95, w, xh)
    return union([sk.stroke(st), bar]), w


LETTERS = {"O": O, "v": v, "e": e, "r": r, "S": S, "i": i, "g": g, "h": h, "t": t}

# Spacing classes: sidebearing per side (left, right) — Tracy-style rhythm.
# s = straight stem side, o = round side, d = diagonal, a = open arm/terminal, z = S
SIDES = {"O": "oo", "v": "dd", "e": "oa", "r": "sa", "S": "zz", "i": "ss", "g": "os", "h": "ss", "t": "aa"}


def set_word(st, sb, word="OverSight", break_extra=0):
    """Place letters with class-based sidebearings. Only the r|S break gets extra space."""
    layers, x = [], 0
    for idx, ch in enumerate(word):
        p, w = LETTERS[ch](st)
        left, right = SIDES[ch]
        if idx > 0:
            x += sb[left]
            if word[idx - 1] == "r" and ch == "S":
                x += break_extra
        layers.append((map_points(p, lambda pt, dx=x: (pt[0] + dx, pt[1])), "over" if idx < 4 else "sight", ch))
        x += w + sb[right]
    return layers
