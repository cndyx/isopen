"""ISO 3098 Type B geometric metrics (clean-room mathematical proportions).

All metrics are derived strictly from ISO 3098 Type B ratios:
  - Nominal height h       = 10 d = 700 units (cap height = 700 at UPM = 1000)
  - Stroke thickness d     =  1 d =  70 units (radius r = 35)
  - Lowercase x-height c1  =  7 d = 490 units (centerline top gy = 6.0)
  - Descender depth c2     =  3 d = 210 units (centerline bottom gy = -3.0)
  - Character spacing a    =  2 d = 140 units (default LSB = 1d, RSB = 1d)
  - Word spacing e         =  6 d = 420 units
  - Italic slant angle     = 15 deg (75 deg from baseline)

At UPM = 1000 and capHeight = 700, SolidCraft's paper scaling (cap_mm / 700)
produces exact ISO 3098 pen widths:
  - 3.5 mm text -> 0.35 mm stroke
  - 5.0 mm text -> 0.50 mm stroke
  - 7.0 mm text -> 0.70 mm stroke
"""

import math

FAMILY_NAME = "ISOpen"
VERSION = "0.2.0"
# head.fontRevision uses one minor digit and two patch digits.
_major, _minor, _patch = map(int, VERSION.split("."))
if _minor >= 10 or _patch >= 100:
    raise ValueError("Font revision requires minor < 10 and patch < 100")
VERSION_FLOAT = _major + _minor / 10 + _patch / 1000

UPM = 1000
D = 70.0              # 1 grid unit = stroke width d = 0.1 h
R = D / 2.0           # stroke half-width = 35.0

CAP_HEIGHT = 700      # 10 d (centerline gy = 0 .. 9)
X_HEIGHT = 490        #  7 d (centerline gy = 0 .. 6)
DESCENDER_DEPTH = 210 #  3 d (centerline gy = -3)

# Vertical font table metrics (generous headroom for diacritics & tall GD&T symbols)
TYPO_ASCENDER = 880
TYPO_DESCENDER = -220
TYPO_LINE_GAP = 100

HHEA_ASCENT = 920
HHEA_DESCENT = -250
HHEA_LINE_GAP = 80

WIN_ASCENT = 980
WIN_DESCENT = 280

DEFAULT_LSB = 1.0     # in grid units (= 70 font units; a = 2d = LSB + RSB)
DEFAULT_RSB = 1.0     # in grid units
SPACE_ADVANCE = 6.0   # word spacing e = 6d = 420 units

# Tabular digit cell: ink width = 5d (centerline 0..4), LSB = 1d, RSB = 1d -> advance = 7d = 490
DIGIT_WIDTH_G = 4.0
DIGIT_ADVANCE = round((DIGIT_WIDTH_G + 1.0 + DEFAULT_LSB + DEFAULT_RSB) * D)  # 490

# ISO 3098-1/2 uses a strict modular drafting grid with zero optical overshoot
OV = 0.0

ITALIC_ANGLE_DEG = 15.0
ITALIC_TAN = math.tan(math.radians(ITALIC_ANGLE_DEG))
