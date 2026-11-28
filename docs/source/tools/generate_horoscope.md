# `generate_horoscope`

Generates a complete Vietnamese **Tử Vi** birth chart (*Thiên Bàn*, 12-house *Địa Bàn*, and 51 *Cách Cục* evaluations), optionally paired with a rendered PNG chart image.

## When to Use

Use `generate_horoscope` whenever you need a full birth chart from raw Solar or Lunar birth details. You do **not** need to call `convert_calendar` beforehand — birth date conversion is handled internally.

## Parameters

| Parameter | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `"Khách"` | Subject's name displayed on the chart |
| `day` | `int` | `1` | Day of birth (`1–31` Solar, `1–30` Lunar) |
| `month` | `int` | `1` | Month of birth (`1–12`) |
| `year` | `int` | `1990` | 4-digit year of birth (`1800–2100`) |
| `hour_val` | `str` | `"12:00"` | Birth hour in **local civil time at birthplace**. Accepts `"14:30"`, `"2:30pm"`, branch names (`"Ngọ"`, `"Tý"`), or branch index `1–12`. |
| `gender_val` | `str` | `"Nam"` | `"Nam"`, `"Nữ"`, `"male"`, `"female"` (case-insensitive) |
| `is_solar` | `bool` | `True` | `True` for Solar (*Dương lịch*), `False` for Lunar (*Âm lịch*) |
| `current_year` | `int \| None` | *current year* | Target Lunar year used for transit overlays when `generate_image=True` |
| `generate_image` | `bool` | `True` | If `True`, renders an A4 PNG chart with bundled Roboto fonts and returns `[Image, chart_data]` |
| `timezone` | `int \| str \| None` | `7` | Civil UTC offset at birthplace (e.g. `7`, `-5`, `"5:30"`). Affects Solar↔Lunar boundary rounding only; see [Timezone Handling](../guides/methodology.md#timezone-handling). |
| `lunar_leap` | `bool` | `False` | Used when `is_solar=False`. Set `True` if the Lunar birth month is a leap month (*tháng nhuận*). Detected automatically for Solar dates. |
| `leap_month_mode` | `str` | `"current"` | Leap-month casting rule: `"current"` (all days use month `M`, default), `"split"` (1–15 → `M`, 16–30 → `M + 1`), or `"next"` (all days → `M + 1`). |

## Return Value

- **`generate_image=True`:** Returns `[Image, chart_data]`, where `Image` is a FastMCP image block pointing to the rendered PNG file and `chart_data` includes `thien_ban`, `dia_ban`, `cach_cuc`, plus `transit_stars`, `target_period`, `dai_han`, and `tieu_han` for `current_year`.
- **`generate_image=False`:** Returns `chart_data` directly (`thien_ban`, `dia_ban`, `cach_cuc`).
- **On validation failure:** Returns a structured error dict (`error`, `error_code`, `details`, `suggestions`).

See [Output Schemas](../guides/schemas.md) for the full field-by-field breakdown.

## Example Response (`generate_image=False`)

Call: `generate_horoscope(name="Nguyễn Văn A", day=10, month=6, year=1995, hour_val="14:30", gender_val="Nam", is_solar=True, generate_image=False)`

```json
{
  "thien_ban": {
    "ten": "Nguyễn Văn A",
    "gioi_tinh": "Nam",
    "ngay_duong": "10/6/1995",
    "ngay_am": "13/5/1995",
    "gio_sinh": "Đinh Mùi",
    "chi_gio_sinh": "Mùi",
    "can_nam": "Ất",
    "chi_nam": "Hợi",
    "can_thang": "Nhâm",
    "chi_thang": "Ngọ",
    "can_ngay": "Nhâm",
    "chi_ngay": "Thân",
    "am_duong_nam_sinh": "Âm",
    "am_duong_menh": "Âm dương thuận lý",
    "hanh_cuc": 5,
    "ten_cuc": "Thổ ngũ Cục",
    "menh_chu": "Cự môn",
    "than_chu": "Thiên cơ",
    "menh": "H",
    "ban_menh": "SƠN ĐẦU HỎA",
    "sinh_khac": "Mệnh sinh Cục",
    "lai_nhan_cung": "Phu thê"
  },
  "cach_cuc": [
    {
      "id": 5,
      "name": "Đan Trì Quế Trì Cách",
      "category": "Cát Cục",
      "description": "Thái Dương cư Thìn Tỵ Ngọ (Đan Trì) hoặc Thái Âm cư Dậu Tuất Hợi (Quế Trì).",
      "reason": "Thái Dương/Thái Âm miếu vượng rực rỡ tại Cung Mệnh."
    }
  ],
  "dia_ban": [
    {
      "cung_so": 1,
      "cung_ten": "Mậu Tý",
      "hanh_cung": "Thủy",
      "cung_chu": "Phụ mẫu",
      "dai_han": 115,
      "tieu_han": "Tuất",
      "cung_than": false,
      "tuan_trung": false,
      "triet_lo": false,
      "quan_he_hinh_hoc": {
        "xung_chieu": "Ngọ",
        "tam_hop": ["Thìn", "Thân"],
        "nhi_hop": "Sửu",
        "giap_cung": ["Hợi", "Sửu"]
      },
      "sao": [
        {
          "id": 9,
          "name": "Tham lang",
          "element": "T",
          "type": 1,
          "direction": "Bắc đẩu tinh",
          "yin_yang": 1,
          "attribute": "Hãm địa"
        }
      ]
    }
  ]
}
```

For a complete sample payload, see [examples/sample_horoscope_output.json](https://github.com/nmhaaa3218/TuViMCP/blob/main/examples/sample_horoscope_output.json).
