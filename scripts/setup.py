"""
poe2-advisor — ingesta de datos desde repoe-fork hacia SQLite local.

Uso:
    python scripts/setup.py

Descarga los JSON de https://repoe-fork.github.io/poe2/ y
https://repoe-fork.github.io/pob-data/poe2/ y construye data/poe2.db.

Requiere: pip install httpx
"""

import httpx
import json
import sqlite3
import os
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
DATA_RAW = ROOT / "data" / "raw"
DB_PATH  = ROOT / "data" / "poe2.db"

DATA_RAW.mkdir(parents=True, exist_ok=True)

BASE_REPOE   = "https://repoe-fork.github.io/poe2"
BASE_POBDATA = "https://repoe-fork.github.io/pob-data/poe2"

FILES = {
    # repoe — datos minados del GGPK
    "skill_gems.json":      f"{BASE_REPOE}/skill_gems.json",
    "skills.json":          f"{BASE_REPOE}/skills.json",
    "mods.json":            f"{BASE_REPOE}/mods.json",
    "base_items.json":      f"{BASE_REPOE}/base_items.json",
    "ascendancies.json":    f"{BASE_REPOE}/ascendancies.json",
    "uniques.json":         f"{BASE_REPOE}/uniques.json",
    "buffs.json":           f"{BASE_REPOE}/buffs.json",
    "keywords.json":        f"{BASE_REPOE}/keywords.json",
    "stats_by_file.json":   f"{BASE_REPOE}/stats_by_file.json",
    "tags.json":            f"{BASE_REPOE}/tags.json",
    # pob-data — datos curados a mano por el equipo de Path of Building
    "pob_Gems.json":        f"{BASE_POBDATA}/Gems.json",
    "pob_ModItem.json":     f"{BASE_POBDATA}/ModItem.json",
    "pob_ModJewel.json":    f"{BASE_POBDATA}/ModJewel.json",
    "pob_ModRunes.json":    f"{BASE_POBDATA}/ModRunes.json",
    "pob_ModCorrupted.json":f"{BASE_POBDATA}/ModCorrupted.json",
    "pob_SkillStatMap.json":f"{BASE_POBDATA}/SkillStatMap.json",
}


# ── Descarga ─────────────────────────────────────────────────────────────────

def download_all(force=False):
    with httpx.Client(timeout=60, follow_redirects=True) as client:
        for filename, url in FILES.items():
            dest = DATA_RAW / filename
            if dest.exists() and not force:
                print(f"  [skip] {filename}")
                continue
            print(f"  [GET]  {filename} ...", end=" ", flush=True)
            r = client.get(url)
            r.raise_for_status()
            dest.write_bytes(r.content)
            kb = len(r.content) // 1024
            print(f"{kb} KB")


# ── Helpers ───────────────────────────────────────────────────────────────────

def load(filename):
    return json.loads((DATA_RAW / filename).read_text(encoding="utf-8"))


# ── Schema ────────────────────────────────────────────────────────────────────

SCHEMA = """
CREATE TABLE IF NOT EXISTS skill_gems (
    id          TEXT PRIMARY KEY,   -- Metadata/Items/Gem/SkillGemXxx
    name        TEXT NOT NULL,
    gem_type    TEXT,               -- active / support
    color       TEXT,               -- r / g / b / w
    tags        TEXT,               -- JSON array
    grants_skills TEXT,             -- JSON array de skill IDs
    recommended_supports TEXT,      -- JSON array
    raw         TEXT                -- JSON completo, por si acaso
);

CREATE TABLE IF NOT EXISTS skills (
    id          TEXT PRIMARY KEY,   -- e.g. FlickerStrikePlayer
    name        TEXT,
    types       TEXT,               -- JSON array (active skill types)
    stats_per_level TEXT,           -- JSON: array de {level, stats{}}
    stat_descriptions TEXT,         -- JSON: descripciones legibles
    raw         TEXT
);

CREATE TABLE IF NOT EXISTS mods (
    id              TEXT PRIMARY KEY,
    name            TEXT,
    generation_type TEXT,           -- prefix / suffix / unique / corrupted
    domain          TEXT,           -- item / flask / jewel / abyss_jewel ...
    group_name      TEXT,
    required_level  INTEGER,
    spawn_tags      TEXT,           -- JSON array de tags donde puede aparecer
    stats           TEXT,           -- JSON: [{id, min, max}]
    raw             TEXT
);

CREATE TABLE IF NOT EXISTS base_items (
    id              TEXT PRIMARY KEY,   -- Metadata/Items/...
    name            TEXT NOT NULL,
    item_class      TEXT,
    tags            TEXT,               -- JSON array
    implicit_mods   TEXT,               -- JSON array de mod IDs
    properties      TEXT,               -- JSON (armour, damage, etc.)
    raw             TEXT
);

CREATE TABLE IF NOT EXISTS uniques (
    id          TEXT PRIMARY KEY,
    name        TEXT NOT NULL,
    base_item   TEXT,
    mods        TEXT,               -- JSON array de strings (texto legible)
    league      TEXT,
    raw         TEXT
);

CREATE TABLE IF NOT EXISTS buffs (
    id          TEXT PRIMARY KEY,
    name        TEXT,
    stats       TEXT,               -- JSON
    raw         TEXT
);

CREATE TABLE IF NOT EXISTS keywords (
    id          TEXT PRIMARY KEY,
    name        TEXT,
    description TEXT,
    raw         TEXT
);

CREATE TABLE IF NOT EXISTS pob_mods (
    id          TEXT PRIMARY KEY,
    source      TEXT,               -- ModItem / ModJewel / ModRunes / ModCorrupted
    name        TEXT,
    type        TEXT,
    affix       TEXT,               -- prefix / suffix
    level       INTEGER,
    stats       TEXT,               -- JSON array de strings con valores
    raw         TEXT
);

CREATE TABLE IF NOT EXISTS pob_gems (
    id          TEXT PRIMARY KEY,
    name        TEXT NOT NULL,
    base_name   TEXT,
    tags        TEXT,               -- JSON array
    quality_type TEXT,
    per_level   TEXT,               -- JSON: {level: {stats}}
    raw         TEXT
);

CREATE TABLE IF NOT EXISTS meta (
    key   TEXT PRIMARY KEY,
    value TEXT
);
"""


# ── Ingesta ───────────────────────────────────────────────────────────────────

def ingest_skill_gems(cur):
    data = load("skill_gems.json")
    rows = []
    for gem_id, g in data.items():
        rows.append((
            gem_id,
            g.get("base_item", {}).get("display_name", ""),
            g.get("gem_type"),
            g.get("color"),
            json.dumps(g.get("tags", [])),
            json.dumps(g.get("grants_skills", [])),
            json.dumps(g.get("recommended_supports", [])),
            json.dumps(g),
        ))
    cur.executemany(
        "INSERT OR REPLACE INTO skill_gems VALUES (?,?,?,?,?,?,?,?)", rows
    )
    print(f"  skill_gems: {len(rows)} filas")


def ingest_skills(cur):
    data = load("skills.json")
    rows = []
    for skill_id, s in data.items():
        # stats_per_level: buscamos el campo que describe stats por nivel
        spl = s.get("stats_per_level") or s.get("per_level") or s.get("levels") or []
        rows.append((
            skill_id,
            s.get("display_name") or s.get("name") or skill_id,
            json.dumps(s.get("types", [])),
            json.dumps(spl),
            json.dumps(s.get("stat_descriptions", [])),
            json.dumps(s),
        ))
    cur.executemany(
        "INSERT OR REPLACE INTO skills VALUES (?,?,?,?,?,?)", rows
    )
    print(f"  skills:     {len(rows)} filas")


def ingest_mods(cur):
    data = load("mods.json")
    rows = []
    for mod_id, m in data.items():
        stats = [
            {"id": s.get("id"), "min": s.get("min"), "max": s.get("max")}
            for s in m.get("stats", [])
        ]
        spawn_tags = list(m.get("spawn_weights", {}).keys()) if isinstance(m.get("spawn_weights"), dict) else []
        rows.append((
            mod_id,
            m.get("name", ""),
            m.get("generation_type"),
            m.get("domain"),
            m.get("group"),
            m.get("required_level", 0),
            json.dumps(spawn_tags),
            json.dumps(stats),
            json.dumps(m),
        ))
    cur.executemany(
        "INSERT OR REPLACE INTO mods VALUES (?,?,?,?,?,?,?,?,?)", rows
    )
    print(f"  mods:       {len(rows)} filas")


def ingest_base_items(cur):
    data = load("base_items.json")
    rows = []
    for item_id, b in data.items():
        props = {k: v for k, v in b.items()
                 if k not in ("name","item_class","tags","implicit_mods","release_state","visual_identity")}
        rows.append((
            item_id,
            b.get("name", item_id.split("/")[-1]),
            b.get("item_class"),
            json.dumps(b.get("tags", [])),
            json.dumps(b.get("implicit_mods", [])),
            json.dumps(props),
            json.dumps(b),
        ))
    cur.executemany(
        "INSERT OR REPLACE INTO base_items VALUES (?,?,?,?,?,?,?)", rows
    )
    print(f"  base_items: {len(rows)} filas")


def ingest_uniques(cur):
    data = load("uniques.json")
    rows = []
    for unique_id, u in data.items():
        rows.append((
            unique_id,
            u.get("name", unique_id.split("/")[-1]),
            u.get("base_item"),
            json.dumps(u.get("mods", [])),
            u.get("league"),
            json.dumps(u),
        ))
    cur.executemany(
        "INSERT OR REPLACE INTO uniques VALUES (?,?,?,?,?,?)", rows
    )
    print(f"  uniques:    {len(rows)} filas")


def ingest_buffs(cur):
    data = load("buffs.json")
    rows = []
    for buff_id, b in data.items():
        rows.append((
            buff_id,
            b.get("name") or b.get("display_name", ""),
            json.dumps(b.get("stats", {})),
            json.dumps(b),
        ))
    cur.executemany(
        "INSERT OR REPLACE INTO buffs VALUES (?,?,?,?)", rows
    )
    print(f"  buffs:      {len(rows)} filas")


def ingest_keywords(cur):
    data = load("keywords.json")
    rows = []
    if isinstance(data, dict):
        for kw_id, k in data.items():
            if isinstance(k, dict):
                rows.append((kw_id, k.get("name", kw_id), k.get("description", ""), json.dumps(k)))
            else:
                rows.append((kw_id, str(k), "", ""))
    cur.executemany(
        "INSERT OR REPLACE INTO keywords VALUES (?,?,?,?)", rows
    )
    print(f"  keywords:   {len(rows)} filas")


def ingest_pob_mods(cur):
    sources = {
        "ModItem":      "pob_ModItem.json",
        "ModJewel":     "pob_ModJewel.json",
        "ModRunes":     "pob_ModRunes.json",
        "ModCorrupted": "pob_ModCorrupted.json",
    }
    total = 0
    for source_name, filename in sources.items():
        try:
            data = load(filename)
        except FileNotFoundError:
            continue
        rows = []
        if isinstance(data, list):
            items = data
        elif isinstance(data, dict):
            items = list(data.values())
        else:
            continue

        for m in items:
            if not isinstance(m, dict):
                continue
            mod_id = m.get("id") or m.get("Id") or f"{source_name}_{total}"
            rows.append((
                f"{source_name}_{mod_id}",
                source_name,
                m.get("name") or m.get("Name", ""),
                m.get("type") or m.get("Type", ""),
                m.get("affix") or m.get("Affix", ""),
                m.get("level") or m.get("Level") or 0,
                json.dumps(m.get("stats") or m.get("Stats") or []),
                json.dumps(m),
            ))
        cur.executemany(
            "INSERT OR REPLACE INTO pob_mods VALUES (?,?,?,?,?,?,?,?)", rows
        )
        total += len(rows)
    print(f"  pob_mods:   {total} filas")


def ingest_pob_gems(cur):
    try:
        data = load("pob_Gems.json")
    except FileNotFoundError:
        return
    rows = []
    if isinstance(data, dict):
        items = data.items()
    else:
        return
    for gem_id, g in items:
        if not isinstance(g, dict):
            continue
        rows.append((
            gem_id,
            g.get("name") or g.get("Name", gem_id),
            g.get("baseName") or g.get("base_name", ""),
            json.dumps(g.get("tags") or g.get("Tags") or []),
            g.get("qualityType") or g.get("quality_type", ""),
            json.dumps(g.get("perLevel") or g.get("per_level") or g.get("levels") or {}),
            json.dumps(g),
        ))
    cur.executemany(
        "INSERT OR REPLACE INTO pob_gems VALUES (?,?,?,?,?,?,?)", rows
    )
    print(f"  pob_gems:   {len(rows)} filas")


# ── Main ──────────────────────────────────────────────────────────────────────

def build_db():
    if DB_PATH.exists():
        DB_PATH.unlink()
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.executescript(SCHEMA)

    print("\n[2/2] Ingesta en SQLite...")
    ingest_skill_gems(cur)
    ingest_skills(cur)
    ingest_mods(cur)
    ingest_base_items(cur)
    ingest_uniques(cur)
    ingest_buffs(cur)
    ingest_keywords(cur)
    ingest_pob_mods(cur)
    ingest_pob_gems(cur)

    import datetime
    cur.execute("INSERT OR REPLACE INTO meta VALUES ('built_at', ?)",
                (datetime.datetime.utcnow().isoformat(),))
    cur.execute("INSERT OR REPLACE INTO meta VALUES ('repoe_version', '4.5.2.1.2')",)
    con.commit()
    con.close()
    size_mb = DB_PATH.stat().st_size / 1024 / 1024
    print(f"\n✓ Base de datos construida: {DB_PATH} ({size_mb:.1f} MB)")


if __name__ == "__main__":
    force = "--force" in sys.argv
    print("[1/2] Descargando JSONs de repoe-fork...")
    download_all(force=force)
    build_db()
    print("\nListo. Usa 'python scripts/query.py <pregunta>' para consultar.")
