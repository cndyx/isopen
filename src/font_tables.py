"""Shared OpenType tables and metric checks for both families."""

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._k_e_r_n import KernTable_format_0

from .metrics import (
    CAP_HEIGHT,
    DIGIT_ADVANCE,
    HHEA_ASCENT,
    HHEA_DESCENT,
    HHEA_LINE_GAP,
    ITALIC_ANGLE_DEG,
    TYPO_ASCENDER,
    TYPO_DESCENDER,
    TYPO_LINE_GAP,
    UPM,
    VERSION_FLOAT,
    WIN_ASCENT,
    WIN_DESCENT,
    X_HEIGHT,
    D,
)

# Clean optical kerning pairs (in font units, subtle and CAD-appropriate)
KERN_PAIRS: dict[tuple[str, str], int] = {
    ("A", "V"): -55,
    ("A", "W"): -45,
    ("A", "T"): -50,
    ("A", "Y"): -55,
    ("V", "A"): -55,
    ("W", "A"): -45,
    ("T", "A"): -50,
    ("Y", "A"): -55,
    ("L", "T"): -50,
    ("L", "V"): -55,
    ("L", "W"): -45,
    ("L", "Y"): -55,
    ("F", "A"): -45,
    ("P", "A"): -45,
    ("T", "o"): -40,
    ("T", "a"): -35,
    ("T", "e"): -40,
    ("T", "r"): -30,
    ("V", "a"): -35,
    ("V", "e"): -35,
    ("V", "o"): -35,
    ("W", "a"): -30,
    ("W", "e"): -30,
    ("W", "o"): -30,
    ("Y", "a"): -40,
    ("Y", "e"): -40,
    ("Y", "o"): -40,
    ("F", "o"): -30,
    ("P", "period"): -45,
    ("F", "period"): -45,
    ("T", "period"): -45,
    ("V", "period"): -45,
    ("W", "period"): -40,
    ("Y", "period"): -45,
    ("r", "period"): -35,
    ("r", "comma"): -35,
}


def configure_common_tables(
    fb: FontBuilder,
    cmap: dict[int, str],
    metrics: dict[str, tuple[int, int]],
    *,
    names: dict[str, str],
    code_pages: int | None = None,
    italic: bool,
) -> None:
    fb.setupCharacterMap(cmap)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(
        ascent=HHEA_ASCENT,
        descent=HHEA_DESCENT,
        lineGap=HHEA_LINE_GAP,
        caretSlopeRise=1000,
        caretSlopeRun=268 if italic else 0,
    )
    fb.setupNameTable(names)
    fs_selection = (
        (0x0080 | 0x0001) if italic else (0x0080 | 0x0040)
    )  # USE_TYPO_METRICS | (ITALIC or REGULAR)
    mac_style = 0x0002 if italic else 0x0000
    fb.setupOS2(
        version=4,
        usWeightClass=400,
        usWidthClass=5,
        fsType=0,  # Installable embedding
        ySubscriptXSize=650,
        ySubscriptYSize=600,
        ySubscriptXOffset=0,
        ySubscriptYOffset=75,
        ySuperscriptXSize=650,
        ySuperscriptYSize=600,
        ySuperscriptXOffset=0,
        ySuperscriptYOffset=350,
        yStrikeoutSize=round(D),
        yStrikeoutPosition=315,
        sTypoAscender=TYPO_ASCENDER,
        sTypoDescender=TYPO_DESCENDER,
        sTypoLineGap=TYPO_LINE_GAP,
        usWinAscent=WIN_ASCENT,
        usWinDescent=WIN_DESCENT,
        sxHeight=X_HEIGHT,
        sCapHeight=CAP_HEIGHT,
        fsSelection=fs_selection,
        achVendID="ISOP",
    )
    if code_pages is not None:
        fb.font["OS/2"].ulCodePageRange1 = code_pages
    fb.setupPost(
        italicAngle=-ITALIC_ANGLE_DEG if italic else 0.0,
        underlinePosition=-140,
        underlineThickness=round(D),
        isFixedPitch=0,
    )
    fb.font["head"].fontRevision = VERSION_FLOAT
    fb.font["head"].macStyle = mac_style

    # Add Format 0 kern table
    valid_names = set(metrics)
    kern_table = newTable("kern")
    kern_table.version = 0
    sub = KernTable_format_0()
    sub.coverage = 1
    sub.format = 0
    sub.version = 0
    sub.kernTable = {
        pair: val
        for pair, val in KERN_PAIRS.items()
        if pair[0] in valid_names and pair[1] in valid_names
    }
    kern_table.kernTables = [sub]
    fb.font["kern"] = kern_table

    if sub.kernTable:
        rules = [
            f"pos {left} {right} {value};"
            for (left, right), value in sub.kernTable.items()
        ]
        addOpenTypeFeaturesFromString(
            fb.font,
            "languagesystem DFLT dflt; languagesystem latn dflt; feature kern {"
            + " ".join(rules)
            + "} kern;",
        )


def validate_metrics(tt: TTFont, *, italic: bool) -> list[str]:
    issues: list[str] = []
    # 1. Exact cap height and UPM
    if tt["head"].unitsPerEm != UPM:
        issues.append(f"UPM mismatch: {tt['head'].unitsPerEm}")
    if tt["OS/2"].sCapHeight != CAP_HEIGHT:
        issues.append(f"sCapHeight mismatch: {tt['OS/2'].sCapHeight}")
    if tt["OS/2"].sxHeight != X_HEIGHT:
        issues.append(f"sxHeight mismatch: {tt['OS/2'].sxHeight}")

    # 2. Exact 'H' true curve extrema [0, 700] (allow +/-1 unit rounding on 15-deg italic circular caps)
    gset = tt.getGlyphSet()
    bp = BoundsPen(gset)
    gset["H"].draw(bp)
    _, h_ymin, _, h_ymax = bp.bounds
    tol = 1.0 if italic else 0.0
    if abs(h_ymin - 0.0) > tol or abs(h_ymax - CAP_HEIGHT) > tol:
        issues.append(
            f"Glyph 'H' true y-bounds expected [0, {CAP_HEIGHT}] (±{tol}), got [{h_ymin:.2f}, {h_ymax:.2f}]"
        )

    # 3. Exact tabular digits 0..9 advance width & horizontal symmetry (Regular)
    for dname in [
        "zero",
        "one",
        "two",
        "three",
        "four",
        "five",
        "six",
        "seven",
        "eight",
        "nine",
    ]:
        adv, _ = tt["hmtx"][dname]
        if adv != DIGIT_ADVANCE:
            issues.append(f"Digit {dname} advance {adv} != {DIGIT_ADVANCE}")
        if not italic:
            dbp = BoundsPen(gset)
            gset[dname].draw(dbp)
            d_lsb = dbp.bounds[0]
            d_rsb = adv - dbp.bounds[2]
            if abs(d_lsb - d_rsb) > 2.0:
                issues.append(
                    f"Digit {dname} asymmetric sidebearings: LSB={d_lsb:.1f}, RSB={d_rsb:.1f}"
                )

    return issues
