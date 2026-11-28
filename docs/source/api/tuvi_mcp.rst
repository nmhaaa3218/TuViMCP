Package Overview
================

The ``tuvi_mcp`` package exposes a small, stable public API backed by private internal modules (``_chart``, ``_transit``, ``_calendar``, ``_auspicious``, ``_rules``, ``_rendering``, ``_engine``, ``_lunar_calendar``).

Top-Level Exports (``tuvi_mcp``)
--------------------------------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Symbol
     - Description
   * - :doc:`Horoscope <horoscope>`
     - Primary entry point: ``from_birth()``, ``chart()``, ``transit()``, ``auspicious()``, ``render_chart()``.
   * - :doc:`BirthInfo <horoscope>`
     - Frozen, validated dataclass holding normalized birth details.
   * - :doc:`HoroscopeResult <results>`
     - Typed birth chart result (``thien_ban``, ``dia_ban``, ``cach_cuc``).
   * - :doc:`TransitResult <results>`
     - Typed Vận Hạn transit result (``dai_han``, ``tieu_han``, ``nguyet_han``, ``nhat_han``, ``transit_stars``).
   * - :doc:`AuspiciousResult <results>`
     - Typed almanac result (Hoàng Đạo, 12 Trực, 28 Tú, Tiết Khí, directions, hours).
   * - :doc:`Gender <enums>`
     - ``Gender.MALE`` (``1``) / ``Gender.FEMALE`` (``-1``) ``IntEnum``.
   * - :doc:`Calendar <enums>`
     - ``Calendar.SOLAR`` / ``Calendar.LUNAR`` enum.

Utility Submodules
------------------

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Module
     - Public Functions
   * - :doc:`tuvi_mcp.calendar <calendar>`
     - ``convert_solar_to_lunar``, ``convert_lunar_to_solar``, ``validate_calendar_convert``
   * - :doc:`tuvi_mcp.auspicious <calendar>`
     - ``get_auspicious_details``
