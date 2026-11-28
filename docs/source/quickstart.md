# Python Library Quickstart

Beyond running as an MCP server, `tuvi_mcp` provides a clean, typed Python API for direct use in applications, scripts, and notebooks.

## 1. Create a `Horoscope` Handle

Use [`Horoscope.from_birth()`](api/horoscope.rst) to validate and normalize birth inputs once:

```python
from tuvi_mcp import Horoscope, Gender, Calendar

h = Horoscope.from_birth(
    name="Nguyễn Văn A",
    year=1995,
    month=6,
    day=10,
    hour="14:30",          # accepts "14:30", "2:30pm", "Mùi", 14 (solar), or 8 (branch 1-12)
    gender="Nam",          # accepts "Nam"/"Nữ", "male"/"female", 1/-1, or Gender.MALE
    calendar="solar",      # accepts "solar"/"lunar" or Calendar.SOLAR / Calendar.LUNAR
    timezone=7,            # UTC offset at birthplace (default: 7.0 for Vietnam/ICT)
)
```

```{tip}
Prefer explicit clock strings like `"12:00"` or `"14:30"` over bare integers `1..12`. Integers `1..12` are interpreted as 1-indexed Earthly Branch numbers (`1=Tý`, `7=Ngọ`, `12=Hợi`) for backward compatibility with traditional branch indices.
```

## 2. Generate the Birth Chart

```python
chart = h.chart()

print(chart.thien_ban["ngay_am"])        # "13/5/1995"
print(chart.thien_ban["can_nam"], chart.thien_ban["chi_nam"])  # "Ất Hợi"
print(chart.thien_ban["ban_menh"])       # "SƠN ĐẦU HỎA"
print(chart.thien_ban["ten_cuc"])        # "Thổ ngũ Cục"
print(chart.thien_ban["sinh_khac"])      # "Mệnh sinh Cục"
print(len(chart.dia_ban))                # 12 houses
print([c["name"] for c in chart.cach_cuc])  # Matched Cách Cục formations

# Serialize to a plain JSON-ready dict
payload = chart.to_dict()
```

All result types (`HoroscopeResult`, `TransitResult`, `AuspiciousResult`) support **both** attribute access (`chart.thien_ban`) and dictionary access (`chart["thien_ban"]`), plus `.to_dict()`.

## 3. Analyze Transits (*Vận Hạn*)

```{important}
`year`, `month`, and `day` in `.transit(...)` are **Lunar** dates. If you have a Solar date, convert it first with `convert_solar_to_lunar`.
```

```python
van_han = h.transit(year=2026, month=5, day=15)

print(van_han.target_period)
# {'current_year': 2026, 'current_year_can_chi': 'Bính Ngọ', 'current_month_lunar': 5, 'current_age': 32}

print("Đại Hạn:", van_han.dai_han["cung_chu"])      # "Phu thê"
print("Tiểu Hạn:", van_han.tieu_han["cung_chu"])    # "Tử tức"
print("Nguyệt Hạn:", van_han.nguyet_han["cung_chu"])  # "Quan lộc"
print("Nhật Hạn:", van_han.nhat_han["cung_chu"])    # "Thiên di"
```

## 4. Evaluate Auspicious Days & Hours

```python
aus = h.auspicious(day=27, month=7, year=2026)

print(aus.am_lich)                        # "14/06/2026 (Bính Ngọ - Năm Ngựa)"
print(aus.ngay_hoang_dao["ten_sao"])      # "Kim Quỹ"
print(aus.truc_ngay["ten"])               # "Trực Nguy"
print(aus.nhi_thap_bat_tu["ten"])         # "Sao Tâm"
print(aus.huong_xuat_hanh["hy_than"])     # "Chính Nam"
print(len(aus.gio_hoang_dao))             # 12 Earthly Branch hours
```

## 5. Render a Print-Ready PNG Chart

`tuvi_mcp` ships with bundled **Roboto** TrueType fonts so Vietnamese diacritics render crisply on headless Linux containers and serverless platforms with no system fonts installed.

```python
# Default bundled Roboto font
png_path = h.render_chart(chart, year=2026)

# Optional custom TTF fonts
png_path = h.render_chart(
    chart,
    year=2026,
    font_path="/path/to/Regular.ttf",
    font_bold_path="/path/to/Bold.ttf",
)
```

## 6. Standalone Calendar Conversion

```python
from tuvi_mcp.calendar import convert_solar_to_lunar, convert_lunar_to_solar

lunar = convert_solar_to_lunar(10, 6, 1995, timezone=7.0)
# {'lunar_day': 13, 'lunar_month': 5, 'lunar_year': 1995, 'lunar_leap': False, 'formatted': '13/5/1995'}

solar = convert_lunar_to_solar(13, 5, 1995, is_leap=False, timezone=7.0)
# {'solar_day': 10, 'solar_month': 6, 'solar_year': 1995, 'formatted': '10/6/1995'}
```
