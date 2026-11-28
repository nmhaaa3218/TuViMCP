# -*- coding: utf-8 -*-
"""
(c) 2026 nmhaaa3218 <manh.ha.3218@gmail.com>

Traditional Vietnamese Tử Vi (Thiên Lương style) accuracy & regression tests.
"""

import importlib
import os
import tempfile

import pytest

from tuvi_mcp import BirthInfo, Horoscope
from tuvi_mcp._auspicious import get_auspicious_details
from tuvi_mcp._calendar import convert_lunar_to_solar
from tuvi_mcp._chart import build_raw_chart, get_horoscope_chart
from tuvi_mcp._engine.AmDuong import nguHanhNapAm, sinhKhac, timHoaLinh
from tuvi_mcp._input import (
    parse_hour,
    parse_solar_hour,
    validate_birth_parameters,
    validate_calendar_convert,
)


def _find_star(chart: dict, star_name: str):
    for c in chart["dia_ban"]:
        for s in c["sao"]:
            if s["name"].strip().lower() == star_name.strip().lower():
                return c["cung_so"], s
    return None, None


def test_storage_module_removed():
    """Verify tuvi_mcp.database and tuvi_mcp._storage are completely removed."""
    with pytest.raises(ModuleNotFoundError):
        importlib.import_module("tuvi_mcp.database")
    with pytest.raises(ModuleNotFoundError):
        importlib.import_module("tuvi_mcp._storage")


def test_sao_singletons_not_mutated_across_charts():
    """Verify star attributes (Thiên hình, Thiên riêu, Tử vi) never leak across charts."""
    c1 = get_horoscope_chart("A", 15, 1, 1990, "12:00", "Nam", is_solar=False)
    c2 = get_horoscope_chart("B", 15, 2, 1990, "12:00", "Nam", is_solar=False)
    c3 = get_horoscope_chart("C", 15, 4, 1990, "12:00", "Nam", is_solar=False)

    # Thiên hình: Dậu (10) = Đắc địa; Tuất (11) = None
    assert _find_star(c1, "Thiên hình")[1]["attribute"] == "Đắc địa"
    assert _find_star(c2, "Thiên hình")[1]["attribute"] is None

    # Thiên riêu: Dần (3) = Đắc địa; Thìn (5) = None
    assert _find_star(c2, "Thiên riêu")[1]["attribute"] == "Đắc địa"
    assert _find_star(c3, "Thiên riêu")[1]["attribute"] is None

    # Holding two DiaBan instances must not mutate the first
    db1, _ = build_raw_chart(15, 1, 1990, 7, 1, False)
    tuvi_before = [s["saoDacTinh"] for c in db1.thapNhiCung[1:] for s in c.cungSao if s["saoID"] == 1][0]
    build_raw_chart(16, 1, 1990, 7, 1, False)
    tuvi_after = [s["saoDacTinh"] for c in db1.thapNhiCung[1:] for s in c.cungSao if s["saoID"] == 1][0]
    assert tuvi_before == tuvi_after


def test_ngu_hanh_sinh_khac_full_matrix():
    """Verify full 5x5 Ngũ Hành Sinh-Khắc truth table (1=Kim, 2=Mộc, 3=Thủy, 4=Hỏa, 5=Thổ)."""
    expected_sinh = {(1, 3), (3, 2), (2, 4), (4, 5), (5, 1)}
    expected_khac = {(1, 2), (2, 5), (5, 3), (3, 4), (4, 1)}

    for i in range(1, 6):
        for j in range(1, 6):
            if i == j:
                exp = 0
            elif (i, j) in expected_sinh:
                exp = 1
            elif (j, i) in expected_sinh:
                exp = 1j
            elif (i, j) in expected_khac:
                exp = -1
            else:
                exp = -1j
            assert sinhKhac(i, j) == exp, f"sinhKhac({i}, {j}) != {exp}"

    # End-to-end: Mệnh Thủy + Hỏa Lục Cục must be 'Mệnh khắc Cục'
    ch = get_horoscope_chart("Thủy-Hỏa", 15, 5, 2004, "12:00", "Nam", is_solar=True)
    assert ch["thien_ban"]["menh"] == "T"
    assert ch["thien_ban"]["hanh_cuc"] == 4
    assert ch["thien_ban"]["sinh_khac"] == "Mệnh khắc Cục"


def test_hoa_linh_ty_dau_suu_starting_palaces():
    """Verify 'Tỵ Dậu Sửu nhân Mão Tuất vị' (Hỏa khởi Mão=4, Linh khởi Tuất=11)."""
    for chi in (6, 10, 2):  # Tỵ, Dậu, Sửu
        # Giờ Tý (1): Hỏa must be at Mão (4), Linh at Tuất (11)
        assert timHoaLinh(chi, 1, 1, 1) == [4, 11]
        assert timHoaLinh(chi, 1, 1, -1) == [4, 11]
        # Giờ Sửu (2): Dương Nam -> Hỏa thuận (Thìn=5), Linh nghịch (Dậu=10)
        assert timHoaLinh(chi, 2, 1, 1) == [5, 10]
        # Giờ Sửu (2): Âm Nam -> Hỏa nghịch (Dần=3), Linh thuận (Hợi=12)
        assert timHoaLinh(chi, 2, 1, -1) == [3, 12]


def test_tu_hoa_no_erroneous_ham_dia_on_loc_quyen():
    """Verify Hóa Lộc and Hóa Quyền are never falsely marked Hãm địa."""
    for year in range(1984, 1994):
        ch = get_horoscope_chart("T", 15, 5, year, "12:00", "Nam", is_solar=True)
        for star_name in ("Hóa lộc", "Hóa quyền"):
            _, s = _find_star(ch, star_name)
            assert s is not None
            assert s["attribute"] != "Hãm địa"


def test_thien_luong_and_thien_dong_metadata():
    """Verify Thiên Lương is Mộc (Thiên Lương style) and Thiên Đồng is Nam đẩu tinh."""
    ch = get_horoscope_chart("T", 15, 5, 1995, "12:00", "Nam", is_solar=True)
    _, tl = _find_star(ch, "Thiên lương")
    _, td = _find_star(ch, "Thiên đồng")
    assert tl["element"] == "M"
    assert td["direction"] == "Nam đẩu tinh"


def test_ban_menh_no_icelandic_eth():
    """Verify all 30 Nạp Âm strings use Vietnamese Đ (U+0110), never Ð (U+00D0)."""
    for dc in range(1, 13):
        for tc in range(1, 11):
            if dc % 2 == tc % 2:
                bm = nguHanhNapAm(dc, tc, True)
                assert "\u00d0" not in bm, f"Found U+00D0 in {bm!r}"


def test_lai_nhan_cung_excludes_ty_suu():
    """Verify Lai Nhân Cung excludes Tý (1) and Sửu (2) for Nhâm and Tân years."""
    # 1992 = Nhâm Thân (Nhâm appears at Tý=1 and Dần=3 -> must pick Dần=3)
    ch_nham = get_horoscope_chart("Nhâm", 15, 5, 1992, "12:00", "Nam", is_solar=True)
    dan_cung = next(c for c in ch_nham["dia_ban"] if c["cung_so"] == 3)
    assert ch_nham["thien_ban"]["lai_nhan_cung"] == dan_cung["cung_chu"]

    # 1991 = Tân Mùi (Tân appears at Sửu=2 and Mão=4 -> must pick Mão=4)
    ch_tan = get_horoscope_chart("Tân", 15, 5, 1991, "12:00", "Nam", is_solar=True)
    mao_cung = next(c for c in ch_tan["dia_ban"] if c["cung_so"] == 4)
    assert ch_tan["thien_ban"]["lai_nhan_cung"] == mao_cung["cung_chu"]


def test_hour_parsing_and_noon_consistency():
    """Verify 12:00 is noon (Ngọ), AM/PM works in both parsers, and invalid hours fail."""
    assert parse_solar_hour("12:00") == 12
    assert parse_solar_hour("12:00pm") == 12
    assert parse_solar_hour("12:00am") == 0
    assert parse_solar_hour("9pm") == 21
    assert parse_hour("12:00") == 7  # Ngọ
    assert parse_hour("9pm") == 12  # Hợi
    assert parse_hour("2:30pm") == 8  # Mùi

    # Default Horoscope.from_birth() must match BirthInfo() default (noon = 12, Ngọ = 7)
    h_default = Horoscope.from_birth()
    assert h_default.birth.hour == 12
    assert h_default.birth.chart_branch() == 7
    assert BirthInfo().hour == 12

    # Invalid clock hour must fail validation
    assert validate_birth_parameters(1, 1, 1990, "99:00", "Nam") is not None


def test_lunar_day_rollover_and_auspicious_lunar_dates():
    """Verify invalid lunar days are rejected and valid lunar dates like 29/2/2025 work."""
    # Lunar month 2/2025 has 29 days -> day 30 must error, not silently roll over
    assert "error" in convert_lunar_to_solar(30, 2, 2025)
    assert validate_calendar_convert(30, 2, 2025, from_solar=False) is not None
    assert validate_calendar_convert(31, 1, 2025, from_solar=False) is not None

    # Lunar 29/2/2025 is valid -> get_auspicious_details(..., is_solar=False) must succeed
    aus = get_auspicious_details(29, 2, 2025, is_solar=False)
    assert "error" not in aus
    assert aus["am_lich"].startswith("29/02/2025")

    # Timezone boundary: 29/1/1968 at tz=8 is 30/12/1967 (Đinh Mùi - Năm Dê), NOT Mậu Thân
    aus_tz8 = get_auspicious_details(29, 1, 1968, is_solar=True, timezone=8)
    assert "30/12/1967" in aus_tz8["am_lich"]
    assert "Đinh Mùi" in aus_tz8["am_lich"]


def test_render_chart_safe_temp_path():
    """Verify render_chart handles slashes/traversal safely inside tempdir."""
    h = Horoscope.from_birth(name="../../A/B", year=1995, month=6, day=10, hour="14:30")
    out_path = h.render_chart()
    try:
        assert os.path.isfile(out_path)
        assert os.path.dirname(os.path.abspath(out_path)) == os.path.abspath(tempfile.gettempdir())
    finally:
        if os.path.exists(out_path):
            os.remove(out_path)


def test_lunar_leap_month_modes_and_direct_input():
    """Verify tháng nhuận handling across current (default), split, next, Lunar input, Late Tý, and transit."""
    # 2025 (Ất Tỵ) has leap month 6:
    #   25/07/2025 Solar == 01/06/2025 (nhuận)
    #   10/08/2025 Solar == 17/06/2025 (nhuận)
    h_day1_default = Horoscope.from_birth(year=2025, month=7, day=25, hour="12:00", gender="Nam")
    c_day1 = h_day1_default.chart()
    assert c_day1.thien_ban["ngay_am"] == "1/6/2025 (nhuận)"
    assert c_day1.thien_ban["thang_nhuan"] is True
    assert c_day1.thien_ban["thang_an_sao"] == 6

    # Direct Lunar input (calendar="lunar", lunar_leap=True) must match Solar input identically
    h_day1_lunar = Horoscope.from_birth(
        year=2025, month=6, day=1, hour="12:00", gender="Nam", calendar="lunar", lunar_leap=True
    )
    c_day1_lunar = h_day1_lunar.chart()
    assert c_day1_lunar.thien_ban["ngay_duong"] == "25/7/2025"
    assert c_day1_lunar.thien_ban["ngay_am"] == "1/6/2025 (nhuận)"
    assert c_day1_lunar.thien_ban["thang_nhuan"] is True
    assert c_day1_lunar.dia_ban == c_day1.dia_ban

    # Compare modes on day 17 of leap month 6 (10/08/2025 Solar)
    c_cur = Horoscope.from_birth(
        year=2025, month=8, day=10, hour="12:00", gender="Nam", leap_month_mode="current"
    ).chart()
    c_split = Horoscope.from_birth(
        year=2025, month=8, day=10, hour="12:00", gender="Nam", leap_month_mode="split"
    ).chart()
    c_next = Horoscope.from_birth(
        year=2025, month=8, day=10, hour="12:00", gender="Nam", leap_month_mode="next"
    ).chart()

    assert c_cur.thien_ban["thang_an_sao"] == 6
    assert c_split.thien_ban["thang_an_sao"] == 7
    assert c_next.thien_ban["thang_an_sao"] == 7

    menh_cur = next(c["cung_so"] for c in c_cur.dia_ban if c["cung_chu"] == "Mệnh")
    menh_split = next(c["cung_so"] for c in c_split.dia_ban if c["cung_chu"] == "Mệnh")
    menh_next = next(c["cung_so"] for c in c_next.dia_ban if c["cung_chu"] == "Mệnh")
    assert menh_split == (menh_cur % 12) + 1
    assert menh_next == menh_split

    # On day 1 (<= 15): split uses M (6), while next uses M + 1 (7)
    c_day1_split = Horoscope.from_birth(
        year=2025, month=7, day=25, hour="12:00", gender="Nam", leap_month_mode="split"
    ).chart()
    c_day1_next = Horoscope.from_birth(
        year=2025, month=7, day=25, hour="12:00", gender="Nam", leap_month_mode="next"
    ).chart()
    assert c_day1_split.thien_ban["thang_an_sao"] == 6
    assert c_day1_next.thien_ban["thang_an_sao"] == 7

    # Transit on a leap-month chart must work cleanly (must not fail parsing "(nhuận)")
    vh = h_day1_default.transit(year=2026, month=5, day=10)
    assert vh.target_period["current_age"] == 2
    assert vh.nguyet_han is not None
    assert vh.nhat_han is not None

    # Late Tý crossing from regular 30/6/2025 (24/07/2025 23:30) into 1/6/2025 (nhuận)
    c_late = Horoscope.from_birth(
        year=2025, month=6, day=30, hour="23:30", gender="Nam", calendar="lunar", lunar_leap=False
    ).chart()
    assert c_late.thien_ban["ngay_duong"] == "24/7/2025"
    assert c_late.thien_ban["ngay_am"] == "1/6/2025 (nhuận)"
    assert c_late.thien_ban["thang_nhuan"] is True

    # Invalid lunar_leap on non-leap month and invalid leap_month_mode must raise ValueError
    with pytest.raises(ValueError):
        Horoscope.from_birth(
            year=2025, month=5, day=1, hour="12:00", gender="Nam", calendar="lunar", lunar_leap=True
        ).chart()
    with pytest.raises(ValueError):
        Horoscope.from_birth(year=2025, month=7, day=25, hour="12:00", leap_month_mode="invalid")
