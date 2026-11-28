Result Types
============

All methods on :class:`~tuvi_mcp.Horoscope` return frozen dataclasses that support:

* **Typed attribute access:** ``chart.thien_ban``, ``van_han.dai_han``, ``aus.truc_ngay``
* **Dictionary-style access:** ``chart["thien_ban"]``, ``"dai_han" in van_han``
* **JSON serialization:** ``result.to_dict()`` returns a plain JSON-serializable ``dict``

HoroscopeResult
---------------

.. autoclass:: tuvi_mcp.HoroscopeResult
   :members:
   :undoc-members:
   :show-inheritance:

TransitResult
-------------

.. autoclass:: tuvi_mcp.TransitResult
   :members:
   :undoc-members:
   :show-inheritance:

AuspiciousResult
----------------

.. autoclass:: tuvi_mcp.AuspiciousResult
   :members:
   :undoc-members:
   :show-inheritance:
