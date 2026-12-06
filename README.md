# grok-lab

Proyecto de práctica: una CLI en Python (sin dependencias externas) que implementa un motor mínimo de **patrones Grok** (el `%{IP:client}` de Logstash) para parsear logs.

## Qué hace

- `parse`: convierte cada línea de log a JSON según un patrón.
- `top`: muestra los valores más frecuentes de un campo (ej. códigos de estado).
- `check`: dice cuántas líneas matchean y muestra las primeras que fallan (sale con código 1 si hay fallas).
- `patterns`: lista los patrones incluidos.

Soporta `%{PATRON}`, `%{PATRON:campo}` y `%{PATRON:campo:int|float}`, patrones anidados y archivos de patrones propios (`-p`, una línea `NOMBRE regex`).

Es un subconjunto: incluye ~25 patrones (IP, HTTPDATE, LOGLEVEL, COMBINEDAPACHELOG, etc.), no la librería completa de Logstash.

## Cómo correrlo

Requiere Python 3.9+.

```bash
python3 -m grok_lab parse '%{COMBINEDAPACHELOG}' examples/access.log
python3 -m grok_lab top '%{COMBINEDAPACHELOG}' examples/access.log -f status
python3 -m grok_lab check '%{COMBINEDAPACHELOG}' examples/access.log
echo '2026-12-06 10:00:00,123 ERROR app.db - fallo' | python3 -m grok_lab parse '%{APPLOG}' -
```

Tests: `python3 -m unittest discover -s tests -t .`

## Estructura

- `grok_lab/engine.py`: expansión de patrones a regex.
- `grok_lab/patterns.py`: biblioteca de patrones.
- `grok_lab/cli.py`: línea de comandos.
