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
| `skill_gems` | Skill gems: metadata, color, tags |
| `skills` | Skills — tipos, mana cost, stat_sets con daño real (leer `raw->stat_sets[0]->per_level`) |
| `mods` | Todos los mods craftables con rangos exactos (min/max) y spawn conditions |
| `base_items` | Todas las bases de items con propiedades e implicits |
| `uniques` | Metadata de uniques (solo nombre e item_class — sin mods) |
| `buffs` | Buffs temporales del juego |
| `keywords` | Mecánicas/keywords del juego |
| `pob_mods` | Mods craftables en formato POB (ModItem, ModJewel, ModRunes, ModCorrupted) |
| `pob_gems` | Gems en formato POB con metadata |
| `pob_skills` | **Skills con stats reales** (actives + supports, de pob-data/Skills/) |
| `pob_uniques` | **Uniques con mods explícitos reales** (de pob-data/Uniques/) |
| `meta` | Metadatos (fecha de build, versión) |

### Recetas de consulta críticas

**Daño base de skill (ej. Comet lvl 20):**
```python
raw = json.loads(skills_row['raw'])
lvl20 = raw['stat_sets'][0]['per_level']['20']
# Comet: {'stats': [{'value':787}, {'value':1181}]}  → 787–1181 daño frío
```

**Stats de support gem (ej. Controlled Destruction):**
```python
# constant_stats: [["stat_id", base_value]], incr_effect: float
# Valor en nivel N = base_value * (1 + incr_effect * (N-1))
# CD lvl20: 25 * (1 + 0.09272*19) ≈ 69% more spell damage
```

**Mods de un unique:**
```python
cur.execute("SELECT name, base, mods FROM pob_uniques WHERE name LIKE '%Temporalis%'")
# mods: JSON array de strings legibles
```

## Jugador: David
- Personaje actual: Gemling Legionnaire (Mercenary ascendancy)
- Build en progreso: shout/warcry Gemling
- Liga: Runes of Aldur (0.5)
- Historial: bloodmage en 0.1 con Temporalis, interés en autobombers

## Cómo consultar la DB en cada sesión

**IMPORTANTE:** El mount de Cowork tiene un límite de ~56 MB para ficheros binarios.
La DB de Windows (poe2.db) supera ese límite y aparece truncada/corrupta si se lee directamente.
**Solución:** siempre construir la DB en /tmp desde los JSONs del mount (que sí funcionan).

### Paso 1 — Reconstruir DB al inicio de sesión (~15 segundos)
```bash
python3 scripts/build_tmp_db.py
```

### Paso 2 — Consultar
```python
import sqlite3, json
con = sqlite3.connect('/tmp/poe2.db')
cur = con.cursor()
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
