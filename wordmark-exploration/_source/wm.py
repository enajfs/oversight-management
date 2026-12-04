"""Wordmark builder: shape text, outline glyphs, apply custom edits, export clean SVG paths."""
import io
import pathops
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.recordingPen import RecordingPen, DecomposingRecordingPen

FONTS = "/home/claude/wm/fonts"


class Font:
    def __init__(self, path, axes):
        f = TTFont(path)
        if "fvar" in f:
            f = instancer.instantiateVariableFont(f, axes)
        f.flavor = None
        buf = io.BytesIO(); f.save(buf)
        self.data = buf.getvalue()
        self.tt = TTFont(io.BytesIO(self.data))
        self.gs = self.tt.getGlyphSet()
        self.upm = self.tt["head"].unitsPerEm
        os2 = self.tt["OS/2"]
        self.cap = os2.sCapHeight
        self.xh = os2.sxHeight
        self.hbfont = hb.Font(hb.Face(self.data))

    def shape(self, text, features=None):
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(self.hbfont, buf, features or {"kern": True, "liga": False})
        order = self.tt.getGlyphOrder()
        out, x = [], 0
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            out.append({"name": order[info.codepoint], "char": text[info.cluster], "x": pos.x_offset,
                        "y": pos.y_offset, "adv": pos.x_advance})
            x += pos.x_advance
        return out

    def glyph_path(self, name, dx=0, dy=0, scale=1.0, sx=None):
        p = pathops.Path()
        rec = DecomposingRecordingPen(self.gs)
        self.gs[name].draw(rec)
        rec.replay(TransformPen(p.getPen(), (sx if sx else scale, 0, 0, scale, dx, dy)))
        p.simplify()
        return p


def union(paths):
    out = pathops.Path()
    for p in paths:
        out = pathops.op(out, p, pathops.PathOp.UNION)
    return out


def diff(a, b):
    return pathops.op(a, b, pathops.PathOp.DIFFERENCE)


def intersect(a, b):
    return pathops.op(a, b, pathops.PathOp.INTERSECTION)


def rect(x0, y0, x1, y1):
    p = pathops.Path(); p.moveTo(x0, y0); p.lineTo(x1, y0); p.lineTo(x1, y1); p.lineTo(x0, y1); p.close()
    return p


def rrect(x0, y0, x1, y1, r):
    """Rounded rectangle (circular corners, cubic approximation)."""
    k = 0.5523 * r
    p = pathops.Path()
    p.moveTo(x0 + r, y0); p.lineTo(x1 - r, y0)
    p.cubicTo(x1 - r + k, y0, x1, y0 + r - k, x1, y0 + r)
    p.lineTo(x1, y1 - r)
    p.cubicTo(x1, y1 - r + k, x1 - r + k, y1, x1 - r, y1)
    p.lineTo(x0 + r, y1)
    p.cubicTo(x0 + r - k, y1, x0, y1 - r + k, x0, y1 - r)
    p.lineTo(x0, y0 + r)
    p.cubicTo(x0, y0 + r - k, x0 + r - k, y0, x0 + r, y0)
    p.close()
    return p


def svg_d(path, flip_h):
    """Path in font units (y up) -> SVG d (y down), flipped around flip_h."""
    rec = RecordingPen(); path.draw(rec)
    pen = SVGPathPen(None, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
    rec.replay(TransformPen(pen, (1, 0, 0, -1, 0, flip_h)))
    return pen.getCommands()


def bounds(paths):
    bs = [p.bounds for p in paths if p.bounds != (0, 0, 0, 0)]
    return (min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs))
