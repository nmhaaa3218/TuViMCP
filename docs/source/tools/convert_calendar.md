# `convert_calendar`

Converts dates between the **Solar** (*Dương lịch*) and Vietnamese **Lunar** (*Âm lịch*) calendars using the Ho Ngọc Đức / Meeus astronomical engine.

## When to Use

- Convert a Solar target date to Lunar before calling [`get_van_han`](get_van_han.md).
- Verify whether a Lunar month is a leap month (*tháng nhuận*) or check valid day counts (29 vs. 30 days).
- You do **not** need this before `generate_horoscope`, which converts birth dates internally.

## Parameters

| Parameter | Type | Default | Description |
|---|---|---|---|
| `day` | `int` | *required* | Day of month (`1–31` Solar, `1–30` Lunar) |
| `month` | `int` | *required* | Month (`1–12`) |
| `year` | `int` | *required* | 4-digit year (`1800–2100`) |
| `from_solar` | `bool` | `True` | `True`: Solar → Lunar. `False`: Lunar → Solar. |
| `lunar_leap` | `bool` | `False` | Used only when `from_solar=False`. Set `True` if the input lunar month is a leap month. |
| `timezone` | `int \| str \| None` | `7` | UTC offset (e.g. `7` for ICT, `8` for CST, `"5:30"` for IST). |

## Return Value

### Solar → Lunar (`from_solar=True`)

Call: `convert_calendar(day=10, month=6, year=1995, from_solar=True)`

```json
{
  "lunar_day": 13,
  "lunar_month": 5,
  "lunar_year": 1995,
  "lunar_leap": false,
  "formatted": "13/5/1995"
}
```

For leap months, `lunar_leap` is `true` and `formatted` includes `" (nhuận)"` (e.g. `"14/6/2025 (nhuận)"`).

### Lunar → Solar (`from_solar=False`)

Call: `convert_calendar(day=13, month=5, year=1995, from_solar=False)`

```json
{
  "solar_day": 10,
  "solar_month": 6,
  "solar_year": 1995,
  "formatted": "10/6/1995"
}
```

### Validation & Errors

Invalid calendar dates (such as February 30 Solar, day 30 of a 29-day Lunar month, or `lunar_leap=True` on a non-leap month/year) return a structured error dictionary:

```json
{
  "error": "Input validation failed",
  "error_code": "INVALID_INPUT_PARAMETER",
  "details": [
    "Unreal Lunar date '30/2/2025' (Invalid lunar date or invalid leap month configuration.)."
  ],
  "suggestions": {
    "day": "Verify the maximum days for the specified Lunar month and year."
  }
}
```
