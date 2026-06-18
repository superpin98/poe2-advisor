"""
build_tmp_db.py — construye /tmp/poe2.db desde los JSONs del mount.

Ejecutar al inicio de cada sesion de Cowork:
    python3 scripts/build_tmp_db.py

Los JSONs se leen del mount (funcionan bien hasta 27 MB).
La DB se escribe en /tmp (local al entorno Linux, no en el mount).
"""

import json, sqlite3, sys, datetime
from pathlib import Path

# Path del mount — se detecta automaticamente
def find_raw():
    candidates = list(Path('/sessions').glob('*/mnt/COSAS3/data/raw'))
    if candidates:
        return candidates[0]
    # fallback: ruta relativa si se ejecuta desde COSAS3
    local = Path('data/raw')
    if local.exists():
        return local
    raise FileNotFoundError('No se encontro data/raw. Ejecuta primero setup.py en Windows.')

RAW = find_raw()
DB  = Path('/tmp/poe2.db')

SCHEMA = """
CREATE TABLE skill_gems (id TEXT PRIMARY KEY, name TEXT, gem_type TEXT, color TEXT,
    tags TEXT, grants_skills TEXT, recommended_supports TEXT, raw TEXT);
CREATE TABLE skills (id TEXT PRIMARY KEY, name TEXT, types TEXT,
    stats_per_level TEXT, stat_descriptions TEXT, raw TEXT);
CREATE TABLE mods (id TEXT PRIMARY KEY, name TEXT, generation_type TEXT, domain TEXT,
    group_name TEXT, required_level INTEGER, spawn_tags TEXT, stats TEXT, raw TEXT);
CREATE TABLE base_items (id TEXT PRIMARY KEY, name TEXT, item_class TEXT,
    tags TEXT, implicit_mods TEXT, properties TEXT, raw TEXT);
CREATE TABLE uniques (id TEXT PRIMARY KEY, name TEXT, base_item TEXT,
    mods TEXT, league TEXT, raw TEXT);
CREATE TABLE buffs (id TEXT PRIMARY KEY, name TEXT, stats TEXT, raw TEXT);
CREATE TABLE keywords (id TEXT PRIMARY KEY, name TEXT, description TEXT, raw TEXT);
CREATE TABLE pob_mods (id TEXT PRIMARY KEY, source TEXT, name TEXT, type TEXT,
    affix TEXT, level INTEGER, stats TEXT, raw TEXT);
CREATE TABLE pob_gems (id TEXT PRIMARY KEY, name TEXT, base_name TEXT, tags TEXT,
    quality_type TEXT, per_level TEXT, raw TEXT);
CREATE TABLE pob_skills (id TEXT PRIMARY KEY, name TEXT, is_support INTEGER,
    color INTEGER, description TEXT, require_types TEXT,
    constant_stats TEXT, incr_effect REAL, levels TEXT, raw TEXT);
CREATE TABLE pob_uniques (id TEXT PRIMARY KEY, name TEXT, slot TEXT,
    base TEXT, mods TEXT, reqs TEXT, raw TEXT);
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);
"""

def load(f):
    return json.loads((RAW / f).read_bytes())

def build():
    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(str(DB))
    cur = con.cursor()
    cur.executescript(SCHEMA)

    # skill_gems
    d = load('skill_gems.json')
    cur.executemany("INSERT OR REPLACE INTO skill_gems VALUES (?,?,?,?,?,?,?,?)", [
        (k, v.get('base_item',{}).get('display_name',''), v.get('gem_type'), v.get('color'),
         json.dumps(v.get('tags',[])), json.dumps(v.get('grants_skills',[])),
         json.dumps(v.get('recommended_supports',[])), json.dumps(v))
        for k,v in d.items()])
    print(f'  skill_gems:  {len(d):>6}')

    # skills
    d = load('skills.json')
    cur.executemany("INSERT OR REPLACE INTO skills VALUES (?,?,?,?,?,?)", [
        (k, v.get('display_name') or v.get('name') or k,
         json.dumps(v.get('types',[])),
         json.dumps(v.get('stats_per_level') or v.get('per_level') or []),
         json.dumps(v.get('stat_descriptions',[])), json.dumps(v))
        for k,v in d.items()])
    print(f'  skills:      {len(d):>6}')

    # mods
    d = load('mods.json')
    rows = []
    for k,m in d.items():
        stats = [{'id':s.get('id'),'min':s.get('min'),'max':s.get('max')} for s in m.get('stats',[])]
        sw = m.get('spawn_weights',{})
        rows.append((k, m.get('name',''), m.get('generation_type'), m.get('domain'),
                     m.get('group'), m.get('required_level',0),
                     json.dumps(list(sw.keys()) if isinstance(sw,dict) else []),
                     json.dumps(stats), json.dumps(m)))
    cur.executemany("INSERT OR REPLACE INTO mods VALUES (?,?,?,?,?,?,?,?,?)", rows)
    print(f'  mods:        {len(rows):>6}')

    # base_items
    d = load('base_items.json')
    cur.executemany("INSERT OR REPLACE INTO base_items VALUES (?,?,?,?,?,?,?)", [
        (k, v.get('name', k.split('/')[-1]), v.get('item_class'),
         json.dumps(v.get('tags',[])), json.dumps(v.get('implicit_mods',[])),
         json.dumps({x:y for x,y in v.items()
                     if x not in ('name','item_class','tags','implicit_mods','release_state','visual_identity')}),
         json.dumps(v))
        for k,v in d.items()])
    print(f'  base_items:  {len(d):>6}')

    # uniques
    d = load('uniques.json')
    cur.executemany("INSERT OR REPLACE INTO uniques VALUES (?,?,?,?,?,?)", [
        (k, v.get('name', k.split('/')[-1]), v.get('base_item'),
         json.dumps(v.get('mods',[])), v.get('league'), json.dumps(v))
        for k,v in d.items()])
    print(f'  uniques:     {len(d):>6}')

    # buffs
    d = load('buffs.json')
    cur.executemany("INSERT OR REPLACE INTO buffs VALUES (?,?,?,?)", [
        (k, v.get('name') or v.get('display_name',''), json.dumps(v.get('stats',{})), json.dumps(v))
        for k,v in d.items()])
    print(f'  buffs:       {len(d):>6}')

    # keywords
    d = load('keywords.json')
    rows = []
    for k,v in d.items():
        if isinstance(v,dict): rows.append((k, v.get('name',k), v.get('description',''), json.dumps(v)))
        else: rows.append((k, str(v), '', ''))
    cur.executemany("INSERT OR REPLACE INTO keywords VALUES (?,?,?,?)", rows)
    print(f'  keywords:    {len(rows):>6}')

    # pob_mods
    total = 0
    for src, fname in [('ModItem','pob_ModItem.json'),('ModJewel','pob_ModJewel.json'),
                        ('ModRunes','pob_ModRunes.json'),('ModCorrupted','pob_ModCorrupted.json')]:
        d = load(fname)
        rows = []
        for mid,m in d.items():
            if not isinstance(m,dict): continue
            stats = [v for kk,v in m.items() if kk.isdigit()]
            rows.append((f'{src}_{mid}', src, mid, m.get('type',''), m.get('affix',''),
                         m.get('level') or 0, json.dumps(stats), json.dumps(m)))
        cur.executemany("INSERT OR REPLACE INTO pob_mods VALUES (?,?,?,?,?,?,?,?)", rows)
        total += len(rows)
    print(f'  pob_mods:    {total:>6}')

    # pob_gems
    d = load('pob_Gems.json')
    cur.executemany("INSERT OR REPLACE INTO pob_gems VALUES (?,?,?,?,?,?,?)", [
        (k, v.get('name',k), v.get('baseName',''), json.dumps(v.get('tags',[])),
         v.get('qualityType',''),
         json.dumps(v.get('perLevel') or v.get('levels') or {}), json.dumps(v))
        for k,v in d.items() if isinstance(v,dict)])
    print(f'  pob_gems:    {len(d):>6}')

    # pob_skills — actives + supports con stats reales por nivel
    skill_files = [
        'pob_skills_act_int.json','pob_skills_act_str.json','pob_skills_act_dex.json',
        'pob_skills_sup_int.json','pob_skills_sup_str.json','pob_skills_sup_dex.json',
        'pob_skills_other.json',
    ]
    total = 0
    for fname in skill_files:
        try: d = load(fname)
        except: continue
        if not isinstance(d, dict): continue
        rows = []
        for sid, s in d.items():
            if not isinstance(s, dict): continue
            stat_sets = s.get('statSets', [])
            ss0 = stat_sets[0] if stat_sets else {}
            rows.append((sid, s.get('name',sid), 1 if s.get('support') else 0,
                         s.get('color',0), s.get('description',''),
                         json.dumps(s.get('requireSkillTypes',[])),
                         json.dumps(ss0.get('constantStats',[])),
                         ss0.get('incrementalEffectiveness',0.0),
                         json.dumps(ss0.get('levels',[])), json.dumps(s)))
        cur.executemany("INSERT OR REPLACE INTO pob_skills VALUES (?,?,?,?,?,?,?,?,?,?)", rows)
        total += len(rows)
    print(f'  pob_skills:  {total:>6}')

    # pob_uniques — mods reales por slot
    uniq_slots = [
        ('amulet','pob_uniq_amulet.json'),('belt','pob_uniq_belt.json'),
        ('body','pob_uniq_body.json'),('boots','pob_uniq_boots.json'),
        ('gloves','pob_uniq_gloves.json'),('helmet','pob_uniq_helmet.json'),
        ('jewel','pob_uniq_jewel.json'),('ring','pob_uniq_ring.json'),
        ('sceptre','pob_uniq_sceptre.json'),('staff','pob_uniq_staff.json'),
        ('wand','pob_uniq_wand.json'),('shield','pob_uniq_shield.json'),
        ('focus','pob_uniq_focus.json'),('flask','pob_uniq_flask.json'),
        ('jewel_special','pob_uniq_jewel_special.json'),
    ]
    total = 0
    for slot, fname in uniq_slots:
        try: d = load(fname)
        except: continue
        if not isinstance(d, list): continue
        rows = []
        for u in d:
            if not isinstance(u, dict): continue
            name = u.get('name','')
            mods = [str(m) for m in u.get('implicitMods',[])] + \
                   [str(m) for m in u.get('explicitMods',[])]
            rows.append((f'{slot}_{name}', name, slot,
                         u.get('base', u.get('baseName','')),
                         json.dumps(mods), json.dumps(u.get('reqs',{})), json.dumps(u)))
        cur.executemany("INSERT OR REPLACE INTO pob_uniques VALUES (?,?,?,?,?,?,?)", rows)
        total += len(rows)
    print(f'  pob_uniques: {total:>6}')

    cur.execute("INSERT INTO meta VALUES ('built_at',?)", (datetime.datetime.now().isoformat(),))
    cur.execute("INSERT INTO meta VALUES ('source','repoe-fork 4.5.2.1.2')")
    cur.execute("INSERT INTO meta VALUES ('raw_path',?)", (str(RAW),))
    con.commit()
    con.close()

    mb = DB.stat().st_size / 1024 / 1024
    print(f'\n✓ DB lista en {DB} ({mb:.1f} MB)')

if __name__ == '__main__':
    print(f'Leyendo JSONs desde: {RAW}')
    build()
