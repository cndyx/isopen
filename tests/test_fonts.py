import pytest
from fontTools.ttLib import TTFont

from src import build, build_gb
from src.font_tables import KERN_PAIRS
from src.metrics import VERSION, VERSION_FLOAT, WIN_ASCENT, WIN_DESCENT


@pytest.fixture(scope="module")
def glyphs():
    return build.collect_all_glyphs()


def test_skeletons_and_coverage(glyphs):
    assert not build.validate_skeleton_continuity(glyphs)
    assert len({g.name for g in glyphs}) == len(glyphs)
    codes = [cp for g in glyphs for cp in g.codepoints]
    assert len(codes) == len(set(codes))
    assert set(range(32, 127)) <= set(codes)
    assert set(map(ord, "⌀⌴⌵↧⌖⊥∥±°ΔΩ")) <= set(codes)


@pytest.fixture(scope="module", params=["Regular", "Italic"])
def fonts(request, tmp_path_factory, glyphs):
    output = tmp_path_factory.mktemp(request.param)
    style = {"style": request.param, "italic": request.param == "Italic"}
    paths = build.build_style(glyphs, output, **style)
    # Exercise merging without requiring the external Zhuque font in unit tests.
    with TTFont(paths[0]) as base:
        bundle = (
            ["u4E00"],
            {"u4E00": base["glyf"]["H"]},
            {"u4E00": (700, 70)},
            {0x4E00: "u4E00"},
        )
        gb, web, _ = build_gb.build_gb_style(glyphs, bundle, output, **style)
    return paths, (gb, web), style["italic"]


def test_outlines_and_metrics(fonts):
    (ttf, otf, _), (gb, _), italic = fonts
    assert build.validate_font(ttf, otf, italic=italic) == []
    with TTFont(ttf) as base, TTFont(gb) as hybrid:
        assert base.getBestCmap() | {0x4E00: "u4E00"} == hybrid.getBestCmap()
        assert base["hmtx"].metrics.items() <= hybrid["hmtx"].metrics.items()
        assert hybrid["OS/2"].ulCodePageRange1 & (1 << 18)
        assert base["head"].yMin >= -WIN_DESCENT
        assert base["head"].yMax <= WIN_ASCENT
        for table, fields in {
            "hhea": ("ascent", "descent", "lineGap", "caretSlopeRun"),
            "OS/2": ("sTypoAscender", "sTypoDescender", "sCapHeight", "sxHeight"),
        }.items():
            for field in fields:
                assert getattr(base[table], field) == getattr(hybrid[table], field)


def test_kerning_and_version(fonts):
    paths, gb_paths, _ = fonts
    for path in paths + gb_paths:
        with TTFont(path) as font:
            assert font["name"].getDebugName(5) == f"Version {VERSION}"
            assert font["head"].fontRevision == pytest.approx(
                VERSION_FLOAT, abs=0.00001
            )
            assert font["kern"].kernTables[0].kernTable == KERN_PAIRS
            gpos = font["GPOS"].table
            feature = next(
                r.Feature
                for r in gpos.FeatureList.FeatureRecord
                if r.FeatureTag == "kern"
            )
            pairs = {}
            for index in feature.LookupListIndex:
                lookup = gpos.LookupList.Lookup[index]
                assert lookup.LookupType == 2
                for sub in lookup.SubTable:
                    for left, group in zip(sub.Coverage.glyphs, sub.PairSet):
                        for pair in group.PairValueRecord:
                            pairs[left, pair.SecondGlyph] = pair.Value1.XAdvance
            assert pairs == KERN_PAIRS


def test_embolden_errors_are_reported(fonts, monkeypatch):
    (ttf, *_), _, _ = fonts
    monkeypatch.setattr(build_gb, "_is_zhuque_target_cp", lambda cp: cp in (65, 66))

    def fail(*args, **kwargs):
        raise ValueError("injected failure")

    monkeypatch.setattr(build_gb.pathops, "simplify", fail)
    with pytest.raises(RuntimeError, match="Failed to embolden 2 glyphs") as error:
        build_gb.extract_zhuque_glyphs(
            ttf,
            set(),
            sx=1,
            sy=1,
            dy=0,
            extra_sb=0,
            embolden=1,
            slant_cjk=False,
            workers=1,
        )
    for expected in ("u0041", "u0042", "injected failure"):
        assert expected in str(error.value)
