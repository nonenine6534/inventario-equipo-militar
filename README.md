# Inventario de equipo militar

Registro de equipo no letal (uniformes, radios, mochilas, herramientas) con stock mínimo y revisiones. Proyecto educativo de práctica de Carlos Destrades (nonenine6534), datos ficticios.

## Problema que resuelve
Saber cuánto hay no basta: hay que saber **qué falta y qué toca revisar**. Cada artículo tiene mínimo por categoría y marca de revisión pendiente; el resumen da la cobertura en estado ok y la lista de atención inmediata.

## Cómo ejecutarlo
```bash
python3 main.py
python3 test_main.py
```
Sin dependencias externas.

## Ejemplo
```text
- Radios (comunicaciones): 8/10 mínimo, bajo mínimo, revisión pendiente
Cobertura ok: 50.0% | Necesitan atención: 2
```

## Mejora del 2026-12-27
- Modelo de equipo con categoría, mínimo y revisión en vez de un cálculo genérico.
- Estados ok/bajo mínimo/agotado, filtro por categoría y cobertura %.
- `test_main.py` con 2 pruebas.
