# PROYECTO: FORJADOR DE BUILDS POR IA — PoE2
## Handoff completo para el Cowork de casa (empieza de 0 con este documento)

> **Visión del producto:** un sistema donde David da sus CRITERIOS en lenguaje natural ("quiero una peonza de hielo que no apunte, mapas en 2-3 min, burst de boss enorme") y la IA **crea una build original desde cero** usando los datos reales del parche, la **valida con el motor de Path of Building**, y la entrega como **guía profesional** (nivel Mobalytics/Maxroll: árbol interactivo, panel de gemas con iconos oficiales, inventario réplica del juego con tooltips, código de importación PoB, roadmap de leveling).
>
> En la instancia del trabajo se construyó un **prototipo funcional end-to-end** (archivo `guia-relojera-de-artilleria.html` — falta pulido, pero el pipeline entero está demostrado). Este documento contiene todo para continuarlo y/o reconstruirlo con la tecnología que decidas (single HTML generado, Node/React, lo que sea — los datos y recetas son agnósticos).

---

## 0. REGLAS DEL PROYECTO (aprendidas a base de errores — innegociables)

1. **SOLO DATOS DEL PARCHE ACTUAL (0.5/0.5.1).** Nunca responder mecánicas de PoE2 de memoria: el conocimiento entrenado es de parches viejos y GGG renombra/cambia todo (ej.: "Magnified Area"→Magnified Effect; "Reduced Cooldown"→Cooldown Recovery; The Vertex ya no da +skills). Fuente canónica = datos de PoB2 (§2). Guías externas: solo con tag [0.5] o fecha verificada.
2. **PREGUNTAR ANTES DE ITERAR.** Si faltan datos (un icono, una textura, un stat), enumerar opciones y preguntar a David. NO fabricar aproximaciones sin avisar — varias iteraciones de árbol "a ojo" le quemaron mucho.
3. **VERIFICAR RENDERS CON VISIÓN PROPIA.** Todo visual generado se rasteriza (cairosvg) y se MIRA antes de entregarse. Tres árboles basura se entregaron por no hacerlo.
4. **Citar procedencia** de cada dato (archivo del data, página, fecha).
5. David: experto en PoE2, español directo, cero paciencia con humo. No sabe programar — las decisiones técnicas las tomas tú, pero las de producto/datos son suyas.

## 1. CRITERIOS DE DAVID (los inputs de prueba del sistema)

Sus preferencias-tipo (sirven como test del producto): mapas 2-3 min · clear de UN botón, idealmente sin apuntar ("peonza") · oneshot/burst de boss (setup previo aceptable) · odia melee de combos lentos · listón de daño real del endgame: rituales T16 con nodo de dureza (+20% por revivido, 4 altares → la build debe matar rares con ×1,7 de vida efectiva). Liga actual: 0.5 "Runes of Aldur" (2026-05-29). Presupuesto típico: ~70 div.

## 2. ARQUITECTURA DEL PIPELINE (demostrada; el activo principal)

```
CRITERIOS (lenguaje natural de David)
   ↓
[1] CAPA DE DATOS — repo PoB2 (git clone, §3.1): gemas, soportes, árbol, bases, únicos, texturas
   ↓
[2] CAPA DE RAZONAMIENTO — la IA escanea TODO (ej.: 566 soportes, 178 notables filtrados,
    8 nodos de ascendencia, ~30 lineage supports) y encadena sinergias numéricas
   ↓
[3] VALIDACIÓN — motor PoB2 headless (§3.2): clase/ascendencia/nodos asignados de verdad,
    DPS calculable, y exporta el código de importación oficial
   ↓
[4] PRESENTACIÓN — guía con assets REALES del juego (§3.4-3.6): árbol completo interactivo,
    iconos oficiales decodificados de las texturas, inventario réplica con tooltips
```

**Caso de estudio completo: "La Relojera de Artillería"** (Echo Comet Chronomancer) — build 100% original creada por este pipeline. Está entera en `guia-relojera-de-artilleria.html` + `relojera-pob-code.txt` (código PoB generado POR el motor). Detalles de la build al final (§6) — sirve de referencia de qué debe producir el sistema.

## 3. RECETAS TÉCNICAS (todo validado; los bugs ya están pagados)

### 3.1 Capa de datos: repo PoB2
```bash
git clone --depth 1 https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2.git
```
Actualizado por la comunidad al día del parche (v0.20.0 = 0.5 completo). Mapa:
- `src/Data/Gems.lua` — 965 gemas (name, gameId, grantedEffectId, tags).
- `src/Data/Skills/{act_int,act_dex,act_str,sup_*,other,minion}.lua` — stats/descripciones/cooldowns por skill; las skills otorgadas por ascendencias están en `other.lua`.
- `src/Data/Bases/*.lua` — bases por slot (armour/evasion/ES, req level) · `src/Data/Uniques/*.lua` — únicos en texto plano.
- `src/TreeData/0_5/tree.json` — árbol completo · `src/TreeData/0_5/*.dds.zst` — spritesheets de iconos de pasivas · `src/Data/Skills/SkillAssets.lua` — coordenadas de iconos de gemas (`ddsCoords`).

### 3.2 Motor PoB2 headless (validación + export de builds)
1. Clonar LuaJIT (`github.com/LuaJIT/LuaJIT`): `make -j4 && make install PREFIX=/tmp/luajit-install` (sin root).
2. Compilar el módulo que falta: clonar `github.com/starwing/luautf8` → `gcc -O2 -shared -fPIC -I/tmp/luajit-install/include/luajit-2.1 lutf8lib.c -o <pob2>/runtime/lua/lua-utf8.so`.
3. Desde `<pob2>/src`, con `LUA_PATH="./?.lua;../runtime/lua/?.lua;../runtime/lua/?/init.lua" LUA_CPATH="../runtime/lua/?.so"`, ejecutar scripts que hagan `dofile("HeadlessWrapper.lua")`.
4. ⚠️ Carga ~35s. En sandbox Cowork: SIEMPRE síncrono con `timeout 41` (los procesos background mueren entre llamadas bash).
5. API: `newBuild()` · `build.spec:SelectClass(id)` / `SelectAscendClass(id)` (ids del motor: Witch 1, Ranger 2, Warrior 6, Sorceress 7, Huntress 8, Mercenary 9, Monk 10, Druid 11) · `build.spec.nodes[nodeId]` + `spec:AllocNode(node)` · `spec:BuildAllDependsAndPaths()` · `build:OnFrame({})` recalcula · `build.calcsTab.mainOutput` (DPS/stats) · **`build:SaveDB("code")` → XML**; Deflate no existe headless: en Python `base64(zlib.compress(xml))` con `+→-`,`/→_` = **código de importación oficial de PoB**.
6. Cargar skills por XML: `loadBuildFromXML` existe pero el parseo de `<Skills>` dio guerra (socketGroups=0) — pendiente de resolver; la vía motor (AllocNode + spec) funciona seguro para árbol/clase. Para DPS con gemas, investigar `SkillsTab` API o arreglar el XML (mirar `Classes/SkillsTab.lua:Load`).

### 3.3 Árbol de pasivas: parsing, ruta y render
- `tree.json`: `nodes` (dict por id) · `groups` (LISTA; ⚠️ **node['group'] es 1-BASED → groups[gi-1]**; el bug produjo espagueti dos veces) · `constants.orbitRadii` y `orbitAnglesByOrbit` (RADIANES).
- Posición: `x = g.x + radii[orbit]*sin(a)`, `y = g.y - radii[orbit]*cos(a)`, `a = angles[orbit][orbitIndex % len]`.
- Conexiones: `node.connections=[{id,orbit}]`, no dirigidas; excluir `ascendancyName` e `isOnlyImage`. **Control de calidad numérico:** mediana de arista ≈264, p90 ≈575; si p90>5000, indexación rota.
- Nodos de inicio de clase: campo `classesStart` (ej. 54447 = Witch/Sorceress).
- Ruta de build: BFS Steiner greedy (conectar target más barato a la ruta acumulada).
- Render fiel: aristas misma group+orbit como ARCOS SVG (`A r r 0 0 {sweep}`); resto rectas. Pan/zoom = manipular viewBox con JS; tooltips por delegación con data-attrs (name/stats de cada nodo).
- ⚠️ SVG: `<use>` solo escala con `<symbol viewBox>`; clip circular de iconos: `clip-path:circle(46%)`.
- Anoints: algunos notables tienen campo `recipe` (3 emociones) y NO se conectan por ruta — se graban en amuleto.

### 3.4 Iconos oficiales (texturas del juego, embebibles)
- Pasivas: `TreeData/0_5/skills_64_64_BC1.dds.zst` (175) y `skills_128_128_BC1.dds.zst` (353). `unzstd` → parsear header DDS (DX10: arraySize en +16; slice = cadena de mips; top mip = w*h/2 bytes BC1) → **ddsCoords es 1-BASED**. Decoder BC1 en numpy (RGB565, bloques 4×4, modo 3-color+alpha si c0<=c1). 281 iconos únicos cubren TODO el árbol.
- Iconos de gemas: `Data/Skills/gem-icons_64_64_BC1.dds.zst` (620; claves ruta Art/2DArt/SkillIcons). Cartas de arte de gemas: `gem-backgrounds_700_372_BC7.dds.zst` (BC7 → `pip install texture2ddecoder`).
- **Los soportes no tienen arte individual en el juego** (genérico; solo 3 lineage con arte en `gem-icons_108_108_RGBA`). Iconos "exactos" de soportes → wiki (§3.5).

### 3.5 Fuentes web de assets (hotlink u offline tras descarga)
- **poe2db**: patrón `https://cdn.poe2db.tw/image/<ruta Art del juego>.webp`. Harvest: fetch `https://poe2db.tw/us/<Nombre_Con_Guiones>` → leer `og:image`. A veces tarda/bloquea bots: reintentar. Páginas de únicos incluyen stats completos + hasta el JSON del trade.
- Cosechados ya (items de la Relojera): Wand05, BodyStrDexInt02, HelmetDexInt06, GlovesDexInt04, BootsDexInt04, StellarAmulet, SapphireRing, Offhand/Shields/Uniques/CrestOfArdura.
- **Fextralife** (soportes, og:image por página, base `https://pathofexile2.wiki.fextralife.com/file/Path-of-Exile-2/`): spell_echo_support_gem_poe2_wiki_guide_64px.png · spell_cascade_support_path_of_exile_2_wiki_guide_64px.png · controlled_destruction_support_gem_poe2_wiki_guide_64px.png · cold_penetration_support_gem_poe2_wiki_guide_64px.png · reduce_cooldown_support_gem_poe2_wiki_guide_64px.png · magnified_effect_path_of_exile_2_wiki_guide_64px.png.
- NO conseguidos aún: textura del panel de inventario (fondo estatuas), iconos cinturón/frascos/charms, resto de soportes y lineage.

### 3.6 Componentes de presentación ya resueltos (en el HTML de referencia)
Árbol completo interactivo (4.093 nodos + 281 iconos vía symbols + ruta dorada + tooltips + pan/zoom) · panel SKILL GEMS estilo juego (icono redondo + sockets con nombre) · inventario réplica (posiciones % medidas de captura real; tooltips estilo PoE: nombre amarillo/naranja, base, implícito gris, afijos azules, anoint cian; SIN slots laterales de Weapon Set II — David los quiere como pestañas Set I/II estilo Mobalytics) · cards de concepto/ascendencia · timeline de leveling · textarea con el código PoB.

## 4. ESTADO DEL PROTOTIPO Y PULIDO PENDIENTE

**Funciona:** pipeline completo datos→razonamiento→motor→guía; código PoB importable; iconos oficiales; árbol fiel.
**Pendiente de pulir (prioridades acordadas):**
1. **Validación DPS automática:** hoy el motor asigna árbol y exporta, pero el DPS con gemas no se calculó (problema XML §3.2.6). Meta: que el pipeline devuelva números (Comet base vs lineages, burst de rotación) y el sistema elija soportes POR NÚMEROS. David instalará PoB2 desktop (no tiene nada aún: https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases) como validador manual mientras tanto.
2. **Visuales:** textura real del panel de inventario + overlay · pestañas Set I/II · iconos restantes · assets offline (descargar y embeber los hotlinks).
3. **Lineage Supports** (gemas trascendentales de 0.5, dropean en Expedition): investigación A MEDIAS. Confirmadas clave: **Zarokh's Refrain** (spells AoE echo ×3 pero ganan cooldown — sinergia brutal con builds de CDR), **Atziri's Impatience** (CDR dramático a cambio de vida/maná/ES al usar), **Uhtred's Exodus/Omen/Augury** (+muchos niveles si exactamente 0/1/2 soportes), **Rakiata's Flow** (los hits tratan las resistencias elementales como INVERTIDAS), Atziri's Call, Atziri's Communion. Releer entera https://poe2db.tw/us/Lineage_Supports (~30; falta el nombre de una que "reoccur up to five times when cast").
4. **Ruta B (opcional, potente):** MCP custom en el PC de David envolviendo el headless (WSL — no instalado; guiarle desde cero, no sabe programar) → la IA llama a PoB en tiempo real sin códigos por chat.
5. **Productizar:** decidir tecnología final (mantener generador de single-HTML vs app Node/React), convertir los pasos ad-hoc en scripts reutilizables, y formalizar el intake de criterios (cuestionario corto estilo el que se usó: economía/objetivo/estilo).

## 5. ARCHIVOS QUE VIAJAN CON ESTE MD (carpeta COSAS3)

- `guia-relojera-de-artilleria.html` — el prototipo de salida (≈4,9 MB; assets base64 extraíbles de él).
- `relojera-pob-code.txt` — código de importación PoB de la build de referencia.
- `leveling-arquera-05.md`, `speedrun-twink-arquera-05.md` — outputs de asesoría previos (contexto secundario; el personaje activo de David es una Deadeye en camino, build destino Spiral Volley Maxroll 0.5.1).

## 6. LA BUILD DE REFERENCIA (qué produjo el pipeline — resumen denso)

**La Relojera de Artillería — Echo Comet Chronomancer (Sorceress, classId motor 7/asc 2).**
- **Idea:** Comet (Cascadable, crit 13%, jump-back innato) + Spell Echo + Spell Cascade + nodo Now and Again (20% echo extra) = lluvia de meteoros de un clic sin apuntar. Anoint **Mystic Avalanche** (nodo 35046, receta Ferocity+Isolation+Suffering): el echo final cascadea otra vez.
- **Ascendencia:** Now and Again → Apex of the Moment (slow 20% aura) → Ultimate Command (**Time Freeze** cd 65s) → Unbound Encore (**Time Snap** cd 40s: resetea los demás cooldowns). Variante tanque: Phased Form + Footprints (Temporal Rift borra el daño aplazado). Otorgada extra: **Inevitable Agony** (cd 2s: acumula el daño y lo revienta en un golpe).
- **Rotación boss:** Agony → Time Freeze → Frost Bomb + Comets → Time Snap → repetir → Agony explota 2 ventanas juntas.
- **Gemas (5L, soportes únicos por skill, tiers cuentan separado):** Comet: Spell Echo·Spell Cascade·Cold Penetration·Pinpoint Critical·Deep Freeze (⚠️ Controlled Destruction ANULA crits — solo pre-transición) | Frost Bomb: CDR II·Magnified Effect·Hourglass | Herald of Ice (shatter chains, alimentado por Deep Freeze) | Elemental Weakness + Cursed Ground + Heightened Curse (alt: Temporal Chains) | Blink + CDR I | flex: Sigil of Power/Arctic Armour. Curses 0.5 existentes: Temporal Chains, Enfeeble, Despair, Elemental Weakness, Vulnerability, Repulsion.
- **Árbol (node IDs 0_5, start 54447, ruta BFS ≈83-90 pts):** 13693 Rhythm of Ice · 7302 Echoing Pulse · 5501 Critical Overload · 5284 Shredding Force · 8483 Ruin · 12412 Temporal Mastery · 33922 Stripped Defences · 24721 Brain Freeze · 41972 Glaciation · 32683 Essence of the Mountain. Descartado: Multitasking (+18 pts).
- **Items:** Volatile Wand (+5 cold spells/spell dmg/flat cold/cast speed/crit) · **Crest of Ardura** (único; base Jingling Crest Shield: 60-100% Armour+ES, +10-20 Int, 30-50% mana regen, **30-50% CDR**) · Stellar Amulet (+atributos; anoint M.A.) · Sacrificial Regalia, Grinning Mask, Secured Wraps, Daggerfoot Shoes (EV/ES ilvl 80 — meta híbrido post-nerf de ES puro en 0.5.1) · Sapphire Rings · Fine Belt.
- **Leveling:** Spark+Frost Bomb → ascensión al 28 (Barya de Desharn) → swap a Comet/Echo/Cascade en acto 3 → mapas con 2.500+ EHP → transición crit.

## 7. DECISIONES DE ARRANQUE EN CASA (acordadas con David el 2026-06-11)

1. **Git/GitHub:** David creará un repo (privado) con la carpeta COSAS3 como raíz, gestionado con **GitHub Desktop** (no usa terminal). Rutina: Pull al empezar, Commit+Push al acabar. El Cowork hace commits locales descriptivos; David pushea. Esto sincroniza el proyecto entre el equipo del trabajo y el de casa.
2. **Tecnología objetivo: app React + Vite, publicada en GitHub Pages.** Arquitectura: cada build forjada = un **JSON de datos** (concepto, ascendencia, gemas+soportes, node IDs, items+afijos, leveling, código PoB); componentes reutilizables la renderizan: `ArbolInteractivo` (tree.json + iconos, §3.3-3.4), `PanelGemas`, `InventarioPoE` (con pestañas Set I/II), `TooltipItem`, `RotacionBoss`, `TimelineLeveling`. El pipeline de la IA pasa de generar HTML a generar el JSON + assets. `guia-relojera-de-artilleria.html` = referencia visual del listón a igualar; su contenido es la primera build a migrar al formato JSON.
3. **Primer arranque sugerido en casa:** (a) leer este MD entero; (b) smoke-test del pipeline (clonar PoB2 + motor headless §3.2 — si arranca, todo lo demás funciona); (c) iniciar el repo; (d) esqueleto React con la Relojera como primera build.

---
*Generado 2026-06-11 por la instancia del trabajo. El objetivo del proyecto en una frase: que David diga "quiero X" y reciba una build original, validada y presentada mejor que las webs de pago. El prototipo demuestra que se puede — ahora toca convertirlo en máquina.*
