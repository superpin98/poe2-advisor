# poe2-advisor — Contexto del proyecto

## Objetivo
Asesor matemáticamente exacto de builds de Path of Exile 2.
Si digo "esta build hace 5M DPS con estos items", tiene que ser CORRECTO porque está basado en las fórmulas exactas del juego.

## Reglas fundamentales
- **poe2db.tw es la fuente de verdad visual** (verificación manual, contraste)
- **repoe-fork.github.io/poe2 es la fuente de ingesta masiva** (JSONs del GGPK)
- **Si falta algún dato para hacer algo bien, PREGUNTAR antes de improvisar**
- Solo datos del parche **0.5 / 0.5.x (Runes of Aldur league)**

## Fuentes de datos
| Fuente | URL | Contenido |
|--------|-----|-----------|
| repoe-fork poe2 | https://repoe-fork.github.io/poe2/ | Todos los datos minados del GGPK |
| repoe-fork pob-data | https://repoe-fork.github.io/pob-data/poe2/ | Datos curados por el equipo de POB |
| poe2db.tw | https://poe2db.tw/us/ | Verificación visual, contraste |

## Base de datos local
- Ruta: `data/poe2.db` (SQLite, gitignoreado)
- Se construye con: `python scripts/setup.py`
- Se reconstruye en cada parche con: `python scripts/setup.py --force`

### Tablas disponibles
| Tabla | Contenido |
|-------|-----------|
| `skill_gems` | Todas las skill gems: metadata, color, tags, supports recomendados |
| `skills` | Skills activas con stats por nivel |
| `mods` | TODOS los mods con rangos exactos (min/max) y condiciones de spawn |
| `base_items` | Todas las bases de items con propiedades e implicits |
| `uniques` | Items únicos con sus mods |
| `buffs` | Buffs temporales del juego |
| `keywords` | Mecánicas/keywords del juego |
| `pob_mods` | Mods en formato POB (ModItem, ModJewel, ModRunes, ModCorrupted) |
| `pob_gems` | Gems en formato POB con stats por nivel calculables |
| `meta` | Metadatos (fecha de build, versión) |

## Jugador: David
- Personaje actual: Gemling Legionnaire (Mercenary ascendancy)
- Build en progreso: shout/warcry Gemling
- Liga: Runes of Aldur (0.5)
- Historial: bloodmage en 0.1 con Temporalis, interés en autobombers

## Cómo consultar la DB en cada sesión
```python
import sqlite3, json
con = sqlite3.connect("data/poe2.db")
cur = con.cursor()

# Ejemplo: buscar todos los mods con "warcry" en el nombre
cur.execute("SELECT id, name, stats FROM mods WHERE name LIKE '%warcry%' OR id LIKE '%Warcry%'")
for row in cur.fetchall():
    print(row[0], row[1], json.loads(row[2]))
```

## Estructura del repo
```
poe2-advisor/
├── CLAUDE.md           ← este archivo
├── .gitignore
├── scripts/
│   └── setup.py        ← descarga JSONs + construye SQLite
├── data/               ← GITIGNOREADO
│   ├── raw/            ← JSONs de repoe-fork
│   └── poe2.db         ← SQLite local
└── analisis/           ← documentos de builds (futuro)
```
