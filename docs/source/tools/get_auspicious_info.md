# `get_auspicious_info`

Evaluates traditional Vietnamese almanac (*Lịch Vạn Niên*) details for any Solar or Lunar date: **Ngày Hoàng Đạo / Hắc Đạo**, **12 Trực**, **28 Tú** (*Nhị Thập Bát Tú*), **24 Tiết Khí**, **Hướng Xuất Hành**, and all **12 Giờ Hoàng Đạo / Hắc Đạo**.

## Parameters

| Parameter | Type | Default | Description |
|---|---|---|---|
| `day` | `int \| None` | *today* | Day of month (`1–31` Solar, `1–30` Lunar) |
| `month` | `int \| None` | *current month* | Month (`1–12`; negative month indicates leap lunar month when `is_solar=False`) |
| `year` | `int \| None` | *current year* | 4-digit year (`1800–2100`) |
| `is_solar` | `bool` | `True` | `True` for Solar (*Dương lịch*), `False` for Lunar (*Âm lịch*) |
| `timezone` | `int \| str \| None` | `7` | UTC offset (integer or `"h:30"` string) for Solar↔Lunar boundary mapping |

```{note}
`duong_lich`, `am_lich`, and lunar year Can-Chi / zodiac fully honor `timezone`. Exact `tiet_khi` timestamps are looked up from UTC+7 J2000 tables and may differ slightly near a solar-term boundary for non-UTC+7 offsets.
```

## Return Value

| Key | Type | Description |
|---|---|---|
| `duong_lich` | `str` | Formatted Solar date (`DD/MM/YYYY`) |
| `am_lich` | `str` | Formatted Lunar date with year Can-Chi and Vietnamese zodiac |
| `can_chi_ngay` | `str` | Day Can-Chi pillar and zodiac animal |
| `tiet_khi_hien_tai` | `str` | Current solar term and entry timestamp |
| `tiet_khi_tiep_theo` | `str` | Next solar term and entry timestamp |
| `ngay_hoang_dao` | `dict` | `is_hoang_dao`, `ten_sao`, `loai` (`Hoàng Đạo` / `Hắc Đạo`), `danh_gia` |
| `truc_ngay` | `dict` | `ten` (12 Trực), `danh_gia`, and traditional advice (`loi_khuyen`) |
| `nhi_thap_bat_tu` | `dict` | `ten` (28 Tú), `dong_vat`, `danh_gia` |
| `huong_xuat_hanh` | `dict` | Travel directions: `hy_than`, `tai_than`, `phuc_than`, `duong_quy_than`, `am_quy_than` |
| `gio_hoang_dao` | `list[dict]` | 12 two-hour Earthly Branch windows with Can-Chi, time range, star, and auspicious flag |

## Example Response

Call: `get_auspicious_info(day=27, month=7, year=2026, is_solar=True)`

```json
{
  "duong_lich": "27/07/2026",
  "am_lich": "14/06/2026 (Bính Ngọ - Năm Ngựa)",
  "can_chi_ngay": "Nhâm Dần (Ngày Hổ)",
  "tiet_khi_hien_tai": "Đại Thử (vào 2026-07-23 03:13:05)",
  "tiet_khi_tiep_theo": "Lập Thu (vào 2026-08-07 19:42:43)",
  "ngay_hoang_dao": {
    "is_hoang_dao": true,
    "ten_sao": "Kim Quỹ",
    "loai": "Hoàng Đạo",
    "danh_gia": "Cát"
  },
  "truc_ngay": {
    "ten": "Trực Nguy",
    "danh_gia": "Hung (Xấu)",
    "loi_khuyen": "Tốt cho cúng tế, cầu an. Kỵ trèo cao, đi thuyền, làm việc mạo hiểm, thi công công trình."
  },
  "nhi_thap_bat_tu": {
    "ten": "Sao Tâm",
    "dong_vat": "Tâm Nguyệt Hồ (Cáo)",
    "danh_gia": "Hung (Xấu)"
  },
  "huong_xuat_hanh": {
    "hy_than": "Chính Nam",
    "tai_than": "Chính Nam",
    "phuc_than": "Đông Nam",
    "duong_quy_than": "Chính Đông",
    "am_quy_than": "Đông Nam"
  },
  "gio_hoang_dao": [
    {
      "chi": "Tý",
      "can_chi": "Canh Tý",
      "khung_gio": "23:00 - 01:00",
      "is_hoang_dao": true,
      "ten_sao": "Thanh Long",
      "loai": "Hoàng Đạo",
      "danh_gia": "Cát"
    }
  ]
}
```
