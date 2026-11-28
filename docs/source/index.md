# TuViMCP

<p class="tuvi-hero-lead">
A stateless Python library and Model Context Protocol (MCP) server for Vietnamese <strong>Tử Vi Đẩu Số</strong> chart calculation, transit analysis (<em>Vận Hạn</em>), lunar–solar calendar conversion, and auspicious date evaluation.
</p>

<div class="tuvi-badges">
  <a href="https://pypi.org/project/tuvi-mcp-server/"><img src="https://img.shields.io/pypi/v/tuvi-mcp-server" alt="PyPI version"></a>
  <a href="https://github.com/nmhaaa3218/TuViMCP/actions/workflows/ci.yml"><img src="https://github.com/nmhaaa3218/TuViMCP/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://opensource.org/licenses/Apache-2.0"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License: Apache 2.0"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-blue.svg" alt="Python 3.10+">
</div>

## Choose Your Track

<div class="tuvi-grid">
  <a class="tuvi-card" href="mcp-setup.html">
    <div class="tuvi-card-title">MCP Server Setup</div>
    <p class="tuvi-card-desc">Connect TuViMCP to Claude Desktop, Cursor, or any MCP client over <code>stdio</code> or Streamable HTTP.</p>
  </a>
  <a class="tuvi-card" href="quickstart.html">
    <div class="tuvi-card-title">Python Library Quickstart</div>
    <p class="tuvi-card-desc">Use the typed <code>Horoscope</code> API, calendar utilities, and PNG chart renderer directly in Python.</p>
  </a>
  <a class="tuvi-card" href="guides/methodology.html">
    <div class="tuvi-card-title">Methodology &amp; School Rules</div>
    <p class="tuvi-card-desc">Thiên Lương conventions, local civil time vs. timezone handling, Late Tý rollover, and 51 Cách Cục.</p>
  </a>
  <a class="tuvi-card" href="guides/schemas.html">
    <div class="tuvi-card-title">Output Schemas</div>
    <p class="tuvi-card-desc">Field-by-field reference for <code>thien_ban</code>, <code>dia_ban</code>, <code>cach_cuc</code>, transits, and structured errors.</p>
  </a>
</div>

## At a Glance

Install from PyPI:

```bash
pip install tuvi-mcp-server
```

Generate a birth chart, inspect Vận Hạn, check an auspicious day, and render a PNG in Python:

```python
from tuvi_mcp import Horoscope

h = Horoscope.from_birth(
    name="Nguyễn Văn A",
    year=1995, month=6, day=10,
    hour="14:30",      # also accepts "Mùi", 14, or 8 (branch index)
    gender="Nam",      # also accepts "male", 1, or Gender.MALE
    calendar="solar",  # or "lunar" / Calendar.LUNAR
)

chart = h.chart()                                  # Thiên Bàn + 12 houses + 51 Cách Cục
van_han = h.transit(year=2026, month=5, day=15)    # Đại / Tiểu / Nguyệt / Nhật Hạn + Lưu tinh
auspicious = h.auspicious(day=27, month=7, year=2026)
png_path = h.render_chart(chart, year=2026)        # Bundled Roboto Unicode PNG
```

## MCP Tools Overview

| Tool | Purpose | Key Output |
|---|---|---|
| [`generate_horoscope`](tools/generate_horoscope.md) | Build a full birth chart with optional PNG image | `[Image, chart_data]` or `chart_data` |
| [`get_van_han`](tools/get_van_han.md) | Transit stars and active Đại / Tiểu / Nguyệt / Nhật Hạn | `transit_stars`, `dai_han`, `tieu_han`, `nguyet_han`, `nhat_han` |
| [`convert_calendar`](tools/convert_calendar.md) | Solar ↔ Lunar date conversion with leap validation | `lunar_*` or `solar_*` + `formatted` |
| [`get_auspicious_info`](tools/get_auspicious_info.md) | Hoàng Đạo, 12 Trực, 28 Tú, Tiết Khí, directions, hours | Full Vietnamese almanac dict |

```{toctree}
:caption: Getting Started
:maxdepth: 1
:hidden:

installation
quickstart
mcp-setup
```

```{toctree}
:caption: Guides
:maxdepth: 1
:hidden:

guides/methodology
guides/schemas
```

```{toctree}
:caption: MCP Tools
:maxdepth: 1
:hidden:

tools/generate_horoscope
tools/get_van_han
tools/convert_calendar
tools/get_auspicious_info
```

```{toctree}
:caption: Python API
:maxdepth: 1
:hidden:

api/tuvi_mcp
api/horoscope
api/results
api/enums
api/calendar
```

```{toctree}
:caption: Project
:maxdepth: 1
:hidden:

changelog
contributing
```
