# `get_van_han`

Calculates yearly transit stars (*Lưu tinh*) and identifies active cycle houses — **Đại Hạn** (10-year), **Tiểu Hạn** (yearly), **Nguyệt Hạn** (monthly), and optional **Nhật Hạn** (daily) — for a target **Lunar** period.

## Prerequisites

```{important}
`current_year`, `current_month`, and `current_day` are strictly **Lunar** dates. If a user asks about a Solar timeframe (for example *"October 2026"* or *"May 15, 2026"*), convert it first with [`convert_calendar`](convert_calendar.md) before calling `get_van_han`.
```

## Parameters

| Parameter | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `"Khách"` | Subject's name |
| `day` | `int` | `1` | Birth day (`1–31` Solar, `1–30` Lunar) |
| `month` | `int` | `1` | Birth month (`1–12`) |
| `year` | `int` | `1990` | Birth year (`1800–2100`) |
| `hour_val` | `str` | `"12:00"` | Local civil birth hour (e.g. `"14:30"`, `"Mùi"`, or branch index `1–12`) |
| `gender_val` | `str` | `"Nam"` | `"Nam"` / `"Nữ"` / `"male"` / `"female"` |
| `is_solar` | `bool` | `True` | `True` if birth date is Solar, `False` if Lunar |
| `current_year` | `int \| None` | *current year* | Target **Lunar** year (`1800–2100`) |
| `current_month` | `int` | `1` | Target **Lunar** month (`1–12`) |
| `current_day` | `int \| None` | `None` | Optional target **Lunar** day (`1–30`). When provided, computes `nhat_han`. |
| `timezone` | `int \| str \| None` | `7` | Civil UTC offset at birthplace (integer or `"h:30"` string) |
| `lunar_leap` | `bool` | `False` | Used when `is_solar=False`. Set `True` if the Lunar birth month is a leap month (*tháng nhuận*). |
| `leap_month_mode` | `str` | `"current"` | Leap-month casting rule for the birth chart (`"current"`, `"split"`, or `"next"`). |

## Return Value

Returns a dictionary containing:

| Key | Description |
|---|---|
| `person_details` | Subject demographics, natal pillars, element, Cục, and Lai Nhân Cung |
| `target_period` | Target Lunar year, Can-Chi, Lunar month, and age (*tuổi mụ*) |
| `transit_stars` | 7 yearly transit stars (*Lưu Thái Tuế*, *Lưu Lộc Tồn*, *Lưu Kình Dương*, *Lưu Đà La*, *Lưu Thiên Mã*, *Lưu Thiên Khốc*, *Lưu Thiên Hư*) with house index & branch |
| `dai_han` | Active 10-year major cycle house (enriched with `transit_stars` in that house) |
| `tieu_han` | Active yearly minor cycle house |
| `nguyet_han` | Active monthly cycle house |
| `nhat_han` | Active daily house when `current_day` is passed, otherwise `None` |

## Example Response

Call: `get_van_han(name="Nguyễn Văn A", day=10, month=6, year=1995, hour_val="14:30", gender_val="Nam", is_solar=True, current_year=2026, current_month=5, current_day=15)`

```json
{
  "person_details": {
    "name": "Nguyễn Văn A",
    "gender": "Nam",
    "birth_solar": "10/6/1995",
    "birth_lunar": "13/5/1995",
    "birth_lunar_year_can_chi": "Ất Hợi",
    "birth_hour": "Đinh Mùi",
    "element": "H",
    "destiny_cuc": "Thổ ngũ Cục",
    "lai_nhan_cung": "Phu thê"
  },
  "target_period": {
    "current_year": 2026,
    "current_year_can_chi": "Bính Ngọ",
    "current_month_lunar": 5,
    "current_age": 32
  },
  "transit_stars": [
    {"name": "Lưu Thái Tuế", "cung_so": 7, "chi": "Ngọ"},
    {"name": "Lưu Lộc Tồn", "cung_so": 6, "chi": "Tỵ"},
    {"name": "Lưu Kình Dương", "cung_so": 7, "chi": "Ngọ"},
    {"name": "Lưu Đà La", "cung_so": 5, "chi": "Thìn"},
    {"name": "Lưu Thiên Mã", "cung_so": 9, "chi": "Thân"},
    {"name": "Lưu Thiên Khốc", "cung_so": 1, "chi": "Tý"},
    {"name": "Lưu Thiên Hư", "cung_so": 1, "chi": "Tý"}
  ],
  "dai_han": {
    "cung_so": 10,
    "cung_ten": "Ất Dậu",
    "cung_chu": "Phu thê",
    "dai_han": 25,
    "transit_stars": []
  },
  "tieu_han": {
    "cung_so": 9,
    "cung_ten": "Giáp Thân",
    "cung_chu": "Tử tức",
    "tieu_han": "Ngọ",
    "transit_stars": ["Lưu Thiên Mã"]
  },
  "nguyet_han": {
    "cung_so": 4,
    "cung_ten": "Kỷ Mão",
    "cung_chu": "Quan lộc",
    "transit_stars": []
  },
  "nhat_han": {
    "cung_so": 6,
    "cung_ten": "Tân Tỵ",
    "cung_chu": "Thiên di",
    "transit_stars": ["Lưu Lộc Tồn"]
  }
}
```

For a complete output sample including full star arrays per house, see [examples/sample_van_han_output.json](https://github.com/nmhaaa3218/TuViMCP/blob/main/examples/sample_van_han_output.json).
