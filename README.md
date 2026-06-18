# poe2-advisor

Asesor matemático de builds para Path of Exile 2.

## Fuente de datos
- Game data: [repoe-fork](https://repoe-fork.github.io/poe2) (mods, gems, skills, ascendancies, passives)
- Verification: [poe2db.tw](https://poe2db.tw)

## Setup
```bash
python scripts/setup.py   # descarga JSONs de repoe-fork y construye data/poe2.db
```

## Estructura
```
scripts/    — ingesta de datos y utilidades
data/       — generado localmente, no en git (JSONs + SQLite)
analisis/   — notas y análisis de builds
```
