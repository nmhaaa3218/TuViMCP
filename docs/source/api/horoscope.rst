Horoscope & BirthInfo
=====================

``Horoscope`` is the recommended entry point for Python consumers. Construct it via ``Horoscope.from_birth(...)`` to validate and normalize inputs once, then call ``.chart()``, ``.transit()``, ``.auspicious()``, or ``.render_chart()``.

The computed natal chart is cached per ``Horoscope`` instance (since ``BirthInfo`` is immutable), so calling ``.chart()``, ``.transit()``, and ``.render_chart()`` on the same handle avoids redundant chart calculations.

Horoscope
---------

.. autoclass:: tuvi_mcp.Horoscope
   :members:
   :undoc-members:
   :show-inheritance:

BirthInfo
---------

.. autoclass:: tuvi_mcp.BirthInfo
   :members:
   :undoc-members:
   :show-inheritance:
