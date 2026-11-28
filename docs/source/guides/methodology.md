# Methodology & School Conventions

Vietnamese **Tử Vi Đẩu Số** spans several classical traditions (*Thiên Lương*, *Vân Đằng Thái Thứ Lang / Tân Biên*, *Trung Châu Phái*, *Khâm Thiên Tứ Hóa*). This page documents the exact computational conventions implemented in `tuvi_mcp` so developers and practitioners know precisely how every chart is constructed.

## Lineage: Thiên Lương Style

`tuvi_mcp` follows **Thiên Lương** conventions (*Số Tử Vi dưới mắt khoa học*) for star placement, combined with the **51 Cách Cục Trung Châu Phái** declarative rule set for formation recognition.

| Rule | `tuvi_mcp` Convention (Thiên Lương) | Notes |
|---|---|---|
| **Vòng Tràng Sinh** | Dương Nam / Âm Nữ **clockwise**; Âm Nam / Dương Nữ **counter-clockwise** | Step 11 is strictly *Thai*, step 12 is strictly *Dưỡng* in both directions. |
| **Thiên Giải** | Starts at Thân (`9`), jumping 2 houses per Lunar month: `dichCung(9, 2*(m - 1))` | Differs from sequential Nam Phái (`dichCung(9, m - 1)`). |
| **Hỏa Tinh / Linh Tinh** | *Thân–Tý–Thìn*: Dần / Tuất; *Dần–Ngọ–Tuất*: Sửu / Mão; *Tỵ–Dậu–Sửu*: Mão / Tuất; *Hợi–Mão–Mùi*: Dậu / Tuất | Dương Nam / Âm Nữ: Hỏa clockwise, Linh counter-clockwise (reversed for Âm Nam / Dương Nữ). |
| **Mệnh Chủ & Thân Chủ** | Mệnh Chủ indexed by **cung Mệnh**; Thân Chủ indexed by **year Earthly Branch** | Standard Thiên Lương / Tân Biên convention. |
| **Lai Nhân Cung** | House whose Heavenly Stem matches the birth-year stem, **excluding Tý (1) and Sửu (2)** | Searches houses `3..12` (Dần → Hợi) so Tân and Nhâm years resolve cleanly to Mão and Dần. |
| **Thiên Lương Element** | **Mộc** (`"M"`) | Modern Vietnamese consensus. |
| **Tuần & Triệt** | Marked on **both** affected adjacent houses (`tuan_trung`, `triet_lo`) | Rendered as `"Tuần"`, `"Triệt"`, or `"Tuần-Triệt"` when both coincide on the same border. |

### Tứ Hóa Table (10 Heavenly Stems)

| Year Stem (*Can Năm*) | Hóa Lộc | Hóa Quyền | Hóa Khoa | Hóa Kỵ |
|---|---|---|---|---|
| **Giáp** | Liêm Trinh | Phá Quân | Vũ Khúc | Thái Dương |
| **Ất** | Thiên Cơ | Thiên Lương | Tử Vi | Thái Âm |
| **Bính** | Thiên Đồng | Thiên Cơ | Văn Xương | Liêm Trinh |
| **Đinh** | Thái Âm | Thiên Đồng | Thiên Cơ | Cự Môn |
| **Mậu** | Tham Lang | Thái Âm | Hữu Bật | Thiên Cơ |
| **Kỷ** | Vũ Khúc | Tham Lang | Thiên Lương | Văn Khúc |
| **Canh** | Thái Dương | Vũ Khúc | Thiên Đồng | Thái Âm |
| **Tân** | Cự Môn | Thái Dương | Văn Khúc | Văn Xương |
| **Nhâm** | Thiên Lương | Tử Vi | Thiên Phủ | Vũ Khúc |
| **Quý** | Phá Quân | Cự Môn | Thái Âm | Tham Lang |

## Hour Input & Late Tý (*Giờ Tý Muộn*)

The 12 traditional two-hour branches map from 24-hour local clock time as follows:

| Branch | Index | Local Clock Window | Branch | Index | Local Clock Window |
|---|---|---|---|---|---|
| **Tý** | 1 | `23:00 – 00:59` | **Ngọ** | 7 | `11:00 – 12:59` |
| **Sửu** | 2 | `01:00 – 02:59` | **Mùi** | 8 | `13:00 – 14:59` |
| **Dần** | 3 | `03:00 – 04:59` | **Thân** | 9 | `15:00 – 16:59` |
| **Mão** | 4 | `05:00 – 06:59` | **Dậu** | 10 | `17:00 – 18:59` |
| **Thìn** | 5 | `07:00 – 08:59` | **Tuất** | 11 | `19:00 – 20:59` |
| **Tỵ** | 6 | `09:00 – 10:59` | **Hợi** | 12 | `21:00 – 22:59` |

- **Late Tý rollover (`23:00 – 23:59`):** When a clock time in hour `23` is supplied (e.g. `"23:15"`), the calculation date rolls forward by **+1 day** for Lunar date, day Can-Chi, and hour Can-Chi calculation while preserving the original civil Solar date in `thien_ban["ngay_duong"]`.
- **Direct branch inputs (`"Tý"`, `1`):** Do **not** trigger a +1 day rollover.
- **Noon vs. midnight:** `"12:00"` and `"12:00pm"` resolve to solar hour `12` (Ngọ); `"12:00am"` and `"00:00"` resolve to solar hour `0` (Tý).

## Timezone Handling

Per Vietnamese Tử Vi consensus, **`hour_val` is always local civil time at the birthplace** — do not convert it to Vietnam time.

The `timezone` parameter (default `7.0` for ICT / Vietnam) adjusts astronomical boundary rounding (new moons and solar terms) in `VnCalendarUtil` when converting Solar ↔ Lunar dates:

- **MCP tools** accept an integer UTC offset (`7`, `-5`, `9`) or an `h:30` string (`"5:30"`, `"-3:30"`), bounded to `[-12, 14]`.
- **Python API (`Horoscope.from_birth`)** accepts any numeric float offset (e.g. `5.75` for Nepal NPT).

```{note}
In `get_auspicious_info`, the Solar ↔ Lunar date mapping (`duong_lich`, `am_lich`, year Can-Chi, and zodiac) fully honors `timezone`. Exact `tiet_khi` timestamps come from J2000-epoch lookup tables anchored at UTC+7 and may differ slightly near a solar-term boundary for non-UTC+7 offsets.
```

## Lunar Leap Months (*Tháng Nhuận*)

When a birth occurs during a Lunar leap month (for example, *tháng 6 nhuận* in 2025), `tuvi_mcp` separates **date identity** (`lunar_leap`) from **chart-casting policy** (`leap_month_mode`):

- **Solar inputs (`is_solar=True`):** Leap months are detected automatically via `VnCalendarUtil`.
- **Lunar inputs (`is_solar=False`):** Pass `lunar_leap=True` to specify the leap month (validated against the astronomical calendar).
- **Casting modes (`leap_month_mode`):**

| Mode | Rule for Leap Month `M` | Reference Lineage |
|---|---|---|
| `"current"` *(default)* | All days `1–30` use month `M` | `tuvi.cohoc.net`, `lyso.vn`, `lasotuvi` |
| `"split"` | Days `1–15` use month `M`; days `16–30` use month `M + 1` | *Trung Châu Phái*, *Tân Biên*, `iztro` |
| `"next"` | All days `1–30` use month `M + 1` | Minority classical *Toàn Thư* rule |

In all modes, `thien_ban` preserves the true calendar date (`ngay_am` includes `" (nhuận)"`, `thang_nhuan: true`) and reports the effective casting month in `thang_an_sao`. For empirical verification (*nghiệm lý*), you can cast both `"current"` and `"next"` / `"split"` charts and compare against life events.

## Astronomical Calendar Engine

All Solar ↔ Lunar conversions run through `tuvi_mcp._lunar_calendar.util.VnCalendarUtil` using the **Ho Ngọc Đức / Jean Meeus** astronomical algorithms:

- **Supported year range:** `1800 – 2100` (verified against golden Vietnamese Lịch Vạn Niên references for modern dates).
- **Strict lunar month length checks:** Every Lunar → Solar conversion checks whether the target lunar month has **29 or 30 days** and rejects out-of-range days instead of silently rolling over into the next month.
- **Leap month validation:** Passing `lunar_leap=True` verifies both that the lunar year has a leap month and that the specified month is the actual leap month of that year.
