"""Parametric centerline-to-outline stroke engine for ISOpen.

Every glyph is described by clean geometric primitives in ISO 3098 grid units:
  - gx = 0 sits at (LSB + R), so outer left ink edge lies at LSB.
  - gy = 0 sits at R (= 35), so outer bottom ink edge lies exactly on y = 0.
  - gy = 9 sits at 665, so outer top ink edge lies exactly on y = 700 (cap height).

For 15-deg Italic, the centerline itself is sheared BEFORE stroke expansion so
every stroke maintains exact uniform width d = 70 everywhere (never thinned or
fattened on diagonals/curves).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Iterable, Sequence

import pathops

from .metrics import D, DEFAULT_LSB, DEFAULT_RSB, ITALIC_TAN, R

Point = tuple[float, float]


# ---------------------------------------------------------------------------
# Geometric primitives in ISO 3098 grid units
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Poly:
    """Open or closed polyline of grid points."""

    pts: tuple[Point, ...]
    closed: bool = False
    stroke_scale: float = 1.0


@dataclass(frozen=True)
class Arc:
    """Circular or elliptical arc in grid units (angles in degrees, CCW from +X)."""

    cx: float
    cy: float
    rx: float
    ry: float
    a0: float
    a1: float
    stroke_scale: float = 1.0


@dataclass(frozen=True)
class Cubic:
    """Cubic Bezier curve in grid units."""

    p0: Point
    p1: Point
    p2: Point
    p3: Point
    stroke_scale: float = 1.0


@dataclass(frozen=True)
class Dot:
    """Solid circular dot (not sheared into an oval in italic; only its center shears)."""

    cx: float
    cy: float
    radius_scale: float = 0.62  # radius = radius_scale * D (default ~43.4 > 35 for crisp dots)


@dataclass(frozen=True)
class FilledPoly:
    """Filled polygon (e.g., solid arrowhead if needed; sheared in italic)."""

    pts: tuple[Point, ...]


Primitive = Poly | Arc | Cubic | Dot | FilledPoly


def line(x0: float, y0: float, x1: float, y1: float, *, stroke_scale: float = 1.0) -> Poly:
    return Poly(((x0, y0), (x1, y1)), closed=False, stroke_scale=stroke_scale)


def poly(*pts: Point, closed: bool = False, stroke_scale: float = 1.0) -> Poly:
    return Poly(tuple(pts), closed=closed, stroke_scale=stroke_scale)


def arc(
    cx: float,
    cy: float,
    rx: float,
    ry: float,
    a0: float,
    a1: float,
    *,
    stroke_scale: float = 1.0,
) -> Arc:
    return Arc(cx, cy, rx, ry, a0, a1, stroke_scale=stroke_scale)


def arc_pt(cx: float, cy: float, rx: float, ry: float, deg: float) -> Point:
    """Return exact (x, y) on an ellipse arc at angle `deg` (zero seam rounding error)."""
    rad = math.radians(deg)
    return (cx + rx * math.cos(rad), cy + ry * math.sin(rad))


def circle(cx: float, cy: float, r: float, *, stroke_scale: float = 1.0) -> Arc:
    return Arc(cx, cy, r, r, 0.0, 360.0, stroke_scale=stroke_scale)


def ellipse(cx: float, cy: float, rx: float, ry: float, *, stroke_scale: float = 1.0) -> Arc:
    return Arc(cx, cy, rx, ry, 0.0, 360.0, stroke_scale=stroke_scale)


def cubic(
    p0: Point, p1: Point, p2: Point, p3: Point, *, stroke_scale: float = 1.0
) -> Cubic:
    return Cubic(p0, p1, p2, p3, stroke_scale=stroke_scale)


def dot(cx: float, cy: float, *, radius_scale: float = 0.62) -> Dot:
    return Dot(cx, cy, radius_scale=radius_scale)


@dataclass
class GlyphDef:
    """Complete parametric definition of a single glyph."""

    name: str
    codepoints: tuple[int, ...]
    width_g: float  # centerline width in grid units (outer ink width = (width_g + 1) * D)
    prims: tuple[Primitive, ...] = field(default_factory=tuple)
    lsb_g: float = DEFAULT_LSB
    rsb_g: float = DEFAULT_RSB
    advance_override: int | None = None  # exact font-unit advance (e.g., tabular digits, space)
    x_shift_g: float = 0.0  # extra centerline shift inside advance box (e.g., centered '1')

    def advance_width(self) -> int:
        if self.advance_override is not None:
            return self.advance_override
        return int(round((self.lsb_g + self.width_g + 1.0 + self.rsb_g) * D))


# ---------------------------------------------------------------------------
# Coordinate transform & analytic cubic arc subdivision
# ---------------------------------------------------------------------------


def _arc_to_cubics(
    cx: float, cy: float, rx: float, ry: float, a0_deg: float, a1_deg: float
) -> list[tuple[Point, Point, Point, Point]]:
    """Convert an elliptical arc into high-precision cubic Bezier segments (<= 60 deg each)."""
    sweep = a1_deg - a0_deg
    if abs(sweep) < 1e-6:
        return []
    n = max(1, int(math.ceil(abs(sweep) / 60.0)))
    step = math.radians(sweep / n)
    alpha = (4.0 / 3.0) * math.tan(step / 4.0)
    segs: list[tuple[Point, Point, Point, Point]] = []
    t0 = math.radians(a0_deg)
    for _ in range(n):
        t1 = t0 + step
        c0, s0 = math.cos(t0), math.sin(t0)
        c1, s1 = math.cos(t1), math.sin(t1)
        p0 = (cx + rx * c0, cy + ry * s0)
        p3 = (cx + rx * c1, cy + ry * s1)
        p1 = (p0[0] - alpha * rx * s0, p0[1] + alpha * ry * c0)
        p2 = (p3[0] + alpha * rx * s1, p3[1] - alpha * ry * c1)
        segs.append((p0, p1, p2, p3))
        t0 = t1
    return segs


def _add_circle_contour(p: pathops.Path, cx: float, cy: float, rad: float) -> None:
    """Append a closed circular contour (4 cubic arcs) to a pathops.Path."""
    k = 0.5522847498307936 * rad
    p.moveTo(cx + rad, cy)
    p.cubicTo(cx + rad, cy + k, cx + k, cy + rad, cx, cy + rad)
    p.cubicTo(cx - k, cy + rad, cx - rad, cy + k, cx - rad, cy)
    p.cubicTo(cx - rad, cy - k, cx - k, cy - rad, cx, cy - rad)
    p.cubicTo(cx + k, cy - rad, cx + rad, cy - k, cx + rad, cy)
    p.close()


def _transform_factory(glyph: GlyphDef, italic: bool):
    """Map grid (gx, gy) -> font units (x, y), applying 15-deg italic shear around cap midpoint."""
    x_base = (glyph.lsb_g + glyph.x_shift_g) * D + R
    y_base = R
    # Shear around cap-height midpoint (y = 350) so italic glyphs stay centered in their advance cell
    # and never overhang excessively into following upright CJK characters (e.g. italic "45" + upright "钢").
    y_pivot = 350.0
    shear = ITALIC_TAN if italic else 0.0

    def tx(pt: Point) -> Point:
        x = x_base + pt[0] * D
        y = y_base + pt[1] * D
        if shear:
            x = x + (y - y_pivot) * shear
        return (x, y)

    return tx


# ---------------------------------------------------------------------------
# Stroke expansion & boolean union via Google Skia (skia-pathops)
# ---------------------------------------------------------------------------


def build_glyph_path(
    glyph: GlyphDef,
    *,
    italic: bool = False,
    clockwise: bool = True,
    conic_tol: float = 1.0,
) -> pathops.Path:
    """Expand a GlyphDef into clean, non-overlapping, properly wound contours.

    clockwise=True  -> TrueType winding (CW outer, CCW holes)
    clockwise=False -> CFF/OTF winding (CCW outer, CW holes)
    """
    if not glyph.prims:
        return pathops.Path()

    tx = _transform_factory(glyph, italic)

    # Group stroked primitives by stroke_scale so each stroke width expands accurately,
    # then union all resulting filled outlines with Skia.
    stroke_groups: dict[float, pathops.Path] = {}
    solid_path = pathops.Path()
    has_solid = False

    def group_for(scale: float) -> pathops.Path:
        key = round(scale, 4)
        p = stroke_groups.get(key)
        if p is None:
            p = pathops.Path()
            stroke_groups[key] = p
        return p

    for prim in glyph.prims:
        if isinstance(prim, Poly):
            if len(prim.pts) < 2:
                continue
            p = group_for(prim.stroke_scale)
            pts = [tx(pt) for pt in prim.pts]
            p.moveTo(*pts[0])
            for pt in pts[1:]:
                p.lineTo(*pt)
            if prim.closed:
                p.close()
        elif isinstance(prim, Arc):
            segs = _arc_to_cubics(prim.cx, prim.cy, prim.rx, prim.ry, prim.a0, prim.a1)
            if not segs:
                continue
            p = group_for(prim.stroke_scale)
            p.moveTo(*tx(segs[0][0]))
            for _, p1, p2, p3 in segs:
                p.cubicTo(*tx(p1), *tx(p2), *tx(p3))
            if abs((prim.a1 - prim.a0) % 360.0) < 1e-4 and abs(prim.a1 - prim.a0) >= 359.9:
                p.close()
        elif isinstance(prim, Cubic):
            p = group_for(prim.stroke_scale)
            p.moveTo(*tx(prim.p0))
            p.cubicTo(*tx(prim.p1), *tx(prim.p2), *tx(prim.p3))
        elif isinstance(prim, Dot):
            cx, cy = tx((prim.cx, prim.cy))
            _add_circle_contour(solid_path, cx, cy, prim.radius_scale * D)
            has_solid = True
        elif isinstance(prim, FilledPoly):
            if len(prim.pts) >= 3:
                pts = [tx(pt) for pt in prim.pts]
                solid_path.moveTo(*pts[0])
                for pt in pts[1:]:
                    solid_path.lineTo(*pt)
                solid_path.close()
                has_solid = True

    combined = pathops.Path()
    for scale, skel in stroke_groups.items():
        width = D * scale
        skel.stroke(width, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4.0)
        skel.convertConicsToQuads(conic_tol)
        combined.addPath(skel)

    if has_solid:
        combined.addPath(solid_path)

    simplified = pathops.simplify(combined, fix_winding=True, clockwise=clockwise)
    return simplified


def path_to_ttf_glyph(path: pathops.Path):
    """Convert a CW-wound pathops.Path (lines + quads + cubics) into a TrueType Glyph."""
    from fontTools.pens.cu2quPen import Cu2QuPen
    from fontTools.pens.roundingPen import RoundingPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen

    tt_pen = TTGlyphPen(None)
    round_pen = RoundingPen(tt_pen)
    cu2qu_pen = Cu2QuPen(round_pen, max_err=1.0, reverse_direction=False)
    path.draw(cu2qu_pen)
    return tt_pen.glyph()


def path_to_cff_charstring(path: pathops.Path, advance_width: int, private_dict):
    """Convert a CCW-wound pathops.Path into a CFF T2CharString via exact quad->cubic elevation."""
    from fontTools.pens.basePen import BasePen, decomposeQuadraticSegment
    from fontTools.pens.roundingPen import RoundingPen
    from fontTools.pens.t2CharStringPen import T2CharStringPen

    class _ExactQuadToCubicPen(BasePen):
        def __init__(self, out_pen):
            super().__init__(None)
            self._out = out_pen

        def _moveTo(self, p0):
            self._out.moveTo(p0)

        def _lineTo(self, p1):
            self._out.lineTo(p1)

        def _curveToOne(self, p1, p2, p3):
            self._out.curveTo(p1, p2, p3)

        def _qCurveToOne(self, p1, p2):
            p0 = self._getCurrentPoint()
            c1 = (p0[0] + (2.0 / 3.0) * (p1[0] - p0[0]), p0[1] + (2.0 / 3.0) * (p1[1] - p0[1]))
            c2 = (p2[0] + (2.0 / 3.0) * (p1[0] - p2[0]), p2[1] + (2.0 / 3.0) * (p1[1] - p2[1]))
            self._out.curveTo(c1, c2, p2)

        def _closePath(self):
            self._out.closePath()

        def _endPath(self):
            self._out.endPath()

    t2_pen = T2CharStringPen(advance_width, None)
    round_pen = RoundingPen(t2_pen)
    path.draw(_ExactQuadToCubicPen(round_pen))
    return t2_pen.getCharString(private=private_dict)


def scale_primitives(
    prims: Iterable[Primitive],
    *,
    scale: float,
    dx: float = 0.0,
    dy: float = 0.0,
    stroke_scale: float = 1.0,
) -> list[Primitive]:
    """Uniformly scale and translate geometric primitives in ISO 3098 grid units."""
    out: list[Primitive] = []
    for prim in prims:
        if isinstance(prim, Poly):
            pts = tuple((x * scale + dx, y * scale + dy) for x, y in prim.pts)
            out.append(Poly(pts, closed=prim.closed, stroke_scale=prim.stroke_scale * stroke_scale))
        elif isinstance(prim, Arc):
            out.append(
                Arc(
                    prim.cx * scale + dx,
                    prim.cy * scale + dy,
                    prim.rx * scale,
                    prim.ry * scale,
                    prim.a0,
                    prim.a1,
                    stroke_scale=prim.stroke_scale * stroke_scale,
                )
            )
        elif isinstance(prim, Cubic):
            tx = lambda pt: (pt[0] * scale + dx, pt[1] * scale + dy)
            out.append(
                Cubic(
                    tx(prim.p0),
                    tx(prim.p1),
                    tx(prim.p2),
                    tx(prim.p3),
                    stroke_scale=prim.stroke_scale * stroke_scale,
                )
            )
        elif isinstance(prim, Dot):
            out.append(Dot(prim.cx * scale + dx, prim.cy * scale + dy, radius_scale=prim.radius_scale * scale))
        elif isinstance(prim, FilledPoly):
            pts = tuple((x * scale + dx, y * scale + dy) for x, y in prim.pts)
            out.append(FilledPoly(pts))
    return out


def compose_glyphs(
    base: GlyphDef,
    extra_prims: Iterable[Primitive],
    *,
    name: str,
    codepoints: tuple[int, ...],
) -> GlyphDef:
    """Create a diacritic or variant glyph by adding primitives onto an existing GlyphDef."""
    return GlyphDef(
        name=name,
        codepoints=codepoints,
        width_g=base.width_g,
        prims=base.prims + tuple(extra_prims),
        lsb_g=base.lsb_g,
        rsb_g=base.rsb_g,
        advance_override=base.advance_override,
        x_shift_g=base.x_shift_g,
    )
