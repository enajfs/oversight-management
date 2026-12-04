"""Builds the four OverSight wordmark concepts as outlined SVGs (no font dependencies)."""
import glob, json, os, re, sys
sys.path.insert(0, "/home/claude/wm")
from wm import *

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/wm/out"
LOGO = "/mnt/user-data/uploads/oversight-logo/oversight-logo/svg"

def fontpath(fam, kind):
    return glob.glob(f"{FONTS}/*{fam}*/package/files/{fam}-latin-{kind}-normal.woff2")[0]

# Logo-system colours (from the OverSight logo manual): the lettering matches the symbol's back square.
COL = {
    "light": {"ink": "#1D2940", "accent": "#3F7F76", "bg": "#FFFFFF"},
    "dark":  {"ink": "#F4F3EF", "accent": "#66ABA0", "bg": "#101B30"},
}


def set_text(f, text, tracking=0, kern_extra=None, per_glyph=None):
    """Lay out glyphs with HarfBuzz kerning + tracking. per_glyph(i, g, x) may return list of (path, role) or None."""
    kern_extra = kern_extra or {}
    layers, x, info = [], 0, []
    sh = f.shape(text)
    for i, g in enumerate(sh):
        if i > 0:
            x += kern_extra.get(sh[i - 1]["char"] + g["char"], 0)
        res = per_glyph(i, g, x) if per_glyph else None
        if res is None:
            res = [(f.glyph_path(g["name"], dx=x + g["x"], dy=g["y"]), "ink")]
        layers += res
        info.append({"char": g["char"], "x": x, "adv": g["adv"]})
        x += g["adv"] + tracking
    return layers, info


# ---------------------------------------------------------------- 1. FUNDAMENT
def fundament():
    """Full capitals O and S, the rest as weight-compensated small caps."""
    fc = Font(fontpath("source-serif-4", "standard"), {"wght": 600, "opsz": 60})
    fs = Font(fontpath("source-serif-4", "standard"), {"wght": 760, "opsz": 60})  # heavier source for small caps
    k = 0.74            # small-cap height ~ x-height, so the word keeps a lowercase rhythm
    widen = 1.05        # small caps are drawn slightly wider than scaled capitals
    text = "OverSight"
    layers, x = [], 0
    track_sc = 42       # small caps need more air than lowercase
    for i, ch in enumerate(text):
        if ch.isupper():
            g = fc.shape(ch)[0]
            layers.append((fc.glyph_path(g["name"], dx=x), "ink"))
            x += g["adv"] + (10 if ch == "O" else 26)
        else:
            g = fs.shape(ch.upper())[0]
            layers.append((fs.glyph_path(g["name"], dx=x, scale=k, sx=k * widen), "ink"))
            x += g["adv"] * k * widen + track_sc
    return fc, layers


# ---------------------------------------------------------------- 2. STRUKTUR
def struktur():
    f = Font(fontpath("manrope", "wght"), {"wght": 600})
    cap = f.cap
    stem = 209          # Manrope 600 vertical stem (measured on I)
    hstem = 0.9 * stem  # horizontals slightly lighter, as in the font

    def pg(i, g, x):
        if g["char"] == "O":
            w = 1330
            x0, x1 = x + 70, x + 70 + w
            r = 0.30 * cap   # corner logic borrowed from the symbol's rounded frame
            outer = rrect(x0, -8, x1, cap + 8, r)
            inner = rrect(x0 + stem, -8 + hstem, x1 - stem, cap + 8 - hstem, r - stem * 0.82)
            g["adv"] = w + 140
            return [(diff(outer, inner), "ink")]
        return None

    layers, info = set_text(f, "OVERSIGHT", tracking=115, per_glyph=pg)
    return f, layers


# ---------------------------------------------------------------- 3. SIGNATUR
def signatur():
    f = Font(fontpath("instrument-sans", "standard"), {"wght": 600, "wdth": 90})
    xh = f.xh
    state = {}

    def pg(i, g, x):
        p = f.glyph_path(g["name"], dx=x)
        if g["char"] == "i":
            stem_part = intersect(p, rect(-5000, -5000, 5000, xh + 40))
            dot = diff(p, rect(-5000, -5000, 5000, xh + 40))
            bx0, by0, bx1, by1 = dot.bounds
            s = (bx1 - bx0) * 1.06
            cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
            sq = rrect(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, s * 0.28)
            return [(stem_part, "ink"), (sq, "accent")]
        if g["char"] == "h":
            state["h_right"] = p.bounds[2]
            state["h_path"] = p
        if g["char"] == "t":
            # crossbar height = what the t's left edge covers
            bar = intersect(p, rect(p.bounds[0], -5000, p.bounds[0] + 12, 5000))
            y0, y1 = bar.bounds[1], bar.bounds[3]
            bridge = rect(state["h_right"] - 40, y0, p.bounds[0] + 20, y1)
            return [(union([p, bridge]), "ink")]
        return [(p, "ink")]

    layers, info = set_text(f, "OverSight", tracking=-4, kern_extra={"ht": -46}, per_glyph=pg)
    return f, layers


# ---------------------------------------------------------------- 4. ROLIG
def rolig():
    f = Font(fontpath("fraunces", "full"), {"wght": 520, "opsz": 72, "SOFT": 100, "WONK": 0})
    k = 0.93  # quiet capitals

    def pg(i, g, x):
        if g["char"] in "OS":
            p = f.glyph_path(g["name"], dx=x, scale=k)
            g["adv"] = round(g["adv"] * k)
            return [(p, "ink")]
        return None

    layers, info = set_text(f, "OverSight", tracking=22, kern_extra={"Ov": -10, "rS": 10}, per_glyph=pg)
    return f, layers


CONCEPTS = [
    ("01-fundament", "Fundament", fundament),
    ("02-struktur", "Struktur", struktur),
    ("03-signatur", "Signatur", signatur),
    ("04-rolig", "Rolig", rolig),
]


def symbol_svg(mode):
    """Official symbol, unchanged, as inner markup + its viewBox."""
    src = open(f"{LOGO}/oversight-symbol{'-dark' if mode == 'dark' else ''}.svg").read()
    vb = re.search(r'viewBox="([^"]+)"', src).group(1)
    inner = re.sub(r"^.*?<svg[^>]*>", "", src, flags=re.S)
    inner = re.sub(r"</svg>\s*$", "", inner)
    inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
    return inner, [float(v) for v in vb.split()]


def write(slug, name, fn):
    f, layers = fn()
    d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
    ink = union([p for p, r in layers if r == "ink"])
    acc = [p for p, r in layers if r == "accent"]
    acc = union(acc) if acc else None
    allp = [ink] + ([acc] if acc else [])
    x0, y0, x1, y1 = bounds(allp)
    cap = f.cap
    pad = 0
    W, H = x1 - x0, y1 - y0
    files = {}
    for mode, c in COL.items():
        # Wordmark alone: tight box, y flipped around top
        def paths(dx, top):
            out = f'<path fill="{c["ink"]}" d="{svg_d(shift(ink, dx, 0), top)}"/>'
            if acc:
                out += f'<path fill="{c["accent"]}" d="{svg_d(shift(acc, dx, 0), top)}"/>'
            return out
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="OverSight">'
               f'<title>OverSight – {name} ({mode})</title>{paths(-x0, y1)}</svg>')
        fn_ = f"wordmark-{mode}.svg"; open(os.path.join(d, fn_), "w").write(svg); files[f"wordmark_{mode}"] = fn_

        # Lockup: symbol 1.3 x cap height, centred on the cap height, gap 0.28 x symbol height (logo manual)
        inner, vb = symbol_svg(mode)
        sym_h = 1.3 * cap
        sym_w = sym_h * vb[2] / vb[3]
        gap = 0.28 * sym_h
        top = max(y1, cap / 2 + sym_h / 2)
        bottom = min(y0, cap / 2 - sym_h / 2)
        LW = sym_w + gap + W
        LH = top - bottom
        sym_y = top - (cap / 2 + sym_h / 2)
        lock = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {LW:.0f} {LH:.0f}" role="img" aria-label="OverSight">'
                f'<title>OverSight – {name} lockup ({mode})</title>'
                f'<svg x="0" y="{sym_y:.1f}" width="{sym_w:.1f}" height="{sym_h:.1f}" viewBox="{" ".join(str(v) for v in vb)}">{inner}</svg>'
                f'{paths(sym_w + gap - x0, top)}</svg>')
        fn_ = f"lockup-{mode}.svg"; open(os.path.join(d, fn_), "w").write(lock); files[f"lockup_{mode}"] = fn_
    return files


def shift(p, dx, dy):
    out = pathops.Path()
    rec = RecordingPen(); p.draw(rec)
    rec.replay(TransformPen(out.getPen(), (1, 0, 0, 1, dx, dy)))
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    manifest = {}
    for slug, name, fn in CONCEPTS:
        manifest[slug] = write(slug, name, fn)
    print(json.dumps(manifest, indent=1))
