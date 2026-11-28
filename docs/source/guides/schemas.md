# Output Schemas & Error Handling

Every function in `tuvi_mcp` produces clean, JSON-serializable dictionaries designed for direct consumption by Python backends and LLM agents.

## Birth Chart (`HoroscopeResult` / `generate_horoscope`)

Top-level keys:

| Key | Type | Description |
|---|---|---|
| `thien_ban` | `dict` | Subject demographics, Can-Chi pillars, element (*Bản Mệnh*), Cục, and Mệnh/Thân masters |
| `dia_ban` | `list[dict]` | Ordered list of all 12 houses (`cung_so` 1 = Tý through 12 = Hợi) |
| `cach_cuc` | `list[dict]` | Matched formations from the 51 Cách Cục Trung Châu Phái rule engine |
| `transit_stars` | `list[dict]` | *(Optional)* Included when `generate_horoscope(..., generate_image=True)` runs with transits |
| `target_period` | `dict` | *(Optional)* Target Lunar year, Can-Chi, month, and age (*tuổi mụ*) |
| `dai_han` / `tieu_han` | `dict` | *(Optional)* Active 10-year and yearly houses when transits are attached |

### `thien_ban` Fields

| Field | Example | Meaning |
|---|---|---|
| `ten`, `gioi_tinh` | `"Nguyễn Văn A"`, `"Nam"` | Name and gender (`"Nam"` / `"Nữ"`) |
| `ngay_duong`, `ngay_am` | `"10/6/1995"`, `"13/5/1995"` | Solar and Lunar dates (`D/M/YYYY`, with `" (nhuận)"` suffix for leap months) |
| `thang_nhuan`, `thang_an_sao` | `false`, `5` | Whether the birth occurred in a Lunar leap month and the effective month (`1..12`) used to cast the chart |
| `gio_sinh`, `can_gio_sinh`, `chi_gio_sinh` | `"Đinh Mùi"`, `4`, `"Mùi"` | Birth hour pillar |
| `can_nam` / `chi_nam` | `"Ất"` / `"Hợi"` | Lunar birth year Can-Chi |
| `can_thang` / `chi_thang` | `"Nhâm"` / `"Ngọ"` | Lunar birth month Can-Chi |
| `can_ngay` / `chi_ngay` | `"Nhâm"` / `"Thân"` | Birth day Can-Chi |
| `am_duong_nam_sinh` | `"Âm"` | Yin/Yang polarity of birth year (`"Dương"` / `"Âm"`) |
| `am_duong_menh` | `"Âm dương thuận lý"` | Alignment between year polarity and Mệnh house polarity |
| `menh`, `ban_menh` | `"H"`, `"SƠN ĐẦU HỎA"` | Element code (`K/M/T/H/O`) and full Nạp Âm destiny |
| `hanh_cuc`, `ten_cuc` | `5`, `"Thổ ngũ Cục"` | Cục element ID (`1..5`) and Vietnamese Cục name |
| `sinh_khac` | `"Mệnh sinh Cục"` | Element interaction between Bản Mệnh and Cục |
| `menh_chu`, `than_chu` | `"Cự môn"`, `"Thiên cơ"` | Ruling stars of Mệnh and Thân |
| `lai_nhan_cung` | `"Phu thê"` | Domain name of the Lai Nhân house |

### `dia_ban` House Object

Each of the 12 items in `dia_ban` has the following shape:

| Field | Type | Description |
|---|---|---|
| `cung_so` | `int` | 1-indexed Earthly Branch (`1=Tý` … `12=Hợi`) |
| `cung_ten` | `str` | House stem + branch (e.g. `"Mậu Tý"`) |
| `hanh_cung` | `str` | House element (`"Thủy"`, `"Thổ"`, `"Mộc"`, `"Hỏa"`, `"Kim"`) |
| `cung_chu` | `str` | Life domain (`"Mệnh"`, `"Phụ mẫu"`, `"Phúc đức"`, `"Điền trạch"`, `"Quan lộc"`, `"Nô bộc"`, `"Thiên di"`, `"Tật ách"`, `"Tài bạch"`, `"Tử tức"`, `"Phu thê"`, `"Huynh đệ"`) |
| `dai_han` | `int` | Starting age (*tuổi mụ*) of this house's 10-year Đại Hạn cycle |
| `tieu_han` | `str` | Yearly Earthly Branch label assigned to this house |
| `cung_than` | `bool` | `True` if this house holds **Thân** |
| `tuan_trung` / `triet_lo` | `bool` | `True` if affected by **Tuần** or **Triệt** |
| `quan_he_hinh_hoc` | `dict` | Static house geometry: `xung_chieu` (opposite), `tam_hop` (2 trine branches), `nhi_hop` (6-harmony branch), `giap_cung` (2 adjacent branches) |
| `sao` | `list[dict]` | Stars located in this house |

### Star (`sao`) Object

| Field | Type | Values / Notes |
|---|---|---|
| `id` | `int` | `1..14` = Chính tinh (major stars); `15..109` = Phụ tinh (auxiliary stars) |
| `name` | `str` | Vietnamese star name (e.g. `"Tử vi"`, `"Hóa lộc"`) |
| `element` | `str` | `"K"` (Kim), `"M"` (Mộc), `"T"` (Thủy), `"H"` (Hỏa), `"O"` (Thổ) |
| `type` | `int` | `1` = Chính tinh; `< 10` = Cát tinh / neutral; `>= 10` = Sát / Bại / Ám / Hình tinh |
| `direction` | `str` | Constellation group (e.g. `"Đế tinh"`, `"Bắc đẩu tinh"`, `"Nam đẩu tinh"`) |
| `yin_yang` | `int \| str` | `1` (Dương), `-1` (Âm), or `""` when unspecified |
| `attribute` | `str \| None` | `"Miếu địa"` (M), `"Vượng địa"` (V), `"Đắc địa"` (Đ), `"Bình hòa"` (B), `"Hãm địa"` (H), or `None` |

### `cach_cuc` Entry

| Field | Description |
|---|---|
| `id`, `name`, `category` | Rule ID (`1..51`), formation name, and category (`"Cát Cục"`, `"Hung Cục"`, etc.) |
| `description`, `reason` | Summary of the formation and why it matched |
| `co_ca`, `binh_chu`, `uu_khuyet_diem` | Classical verse (*Cổ ca*), commentary (*Bình chú*), and strengths/weaknesses |

---

## Error Handling

- **Python `Horoscope` class:** Raises `ValueError` on invalid birth inputs, dates, hours, or transit parameters.
- **MCP tools & functional helpers (`tuvi_mcp.calendar`, `tuvi_mcp.auspicious`):** Never crash on bad user input; instead return a structured error dictionary that LLM agents can self-correct from:

```json
{
  "error": "Input validation failed",
  "error_code": "INVALID_INPUT_PARAMETER",
  "details": [
    "Unreal date '31/2/2024' (February 31, 2024 does not exist)."
  ],
  "suggestions": {
    "day": "Provide a real calendar date. February 2024 has a maximum of 29 days (1-29)."
  }
}
```
