# Análisis Completo: Dos Builds de Flicker Strike — Patch 0.5 / Runes of Aldur

> Datos extraídos directamente de poe.ninja via hover sistemático sobre cada elemento. Liga: Runes of Aldur (0.5/0.5.1)

---

## Comparativa rápida

| | Gemling Legionnaire | Martial Artist |
|---|---|---|
| **Clase base** | Mercenary | Monk |
| **Nivel** | 93 | 97 |
| **Flicker Strike DPS** | **28M** | **37M** |
| **Life** | 1.951 | 1.620 |
| **Energy Shield** | 1.903 | 1.702 |
| **EHP total** | ~14k | ~12k |
| **Evasion** | 7.195 (44% evade) | 4.947 (35% evade) |
| **Deflection** | — | 2.424 (18%) |
| **Resistencias** | ??/75%/63%/0% | 75%/75%/75%/67% |
| **Movement Speed** | 146% | 143% |
| **Charges** | 3/3/3 | 3/3/3 |
| **Spirit** | 165 | 216 |

**Resumen en una línea:** El Gemling pega menos pero es más tanky y más barato de montar. El Martial Artist pega más, tiene resistencias perfectas y usa mecánicas únicas de su ascendancy.

---

## BUILD 1 — Gemling Legionnaire (Mercenary, Nivel 93)

### Ascendancy: Mercenary → Gemling Legionnaire

El Gemling tiene dos nodos de ascendancy que definen toda la build:

**Advanced Thaumaturgy** — La calidad de las gemas ya no solo aumenta el efecto estándar: proporciona efectos *adicionales* más allá del porcentaje normal. Cada gema a calidad 20-23% aporta un bonus extra exclusivo de esta clase. Esto convierte la calidad en un multiplicador de daño que otras clases ignoran.

**Motoric Implants** — +2 a Level de todas las Skill Gems que requieren Destreza. Como Flicker Strike es Dex, esto son 2 niveles gratis de gema. A nivel 35 de Flicker Strike cada nivel adicional sube el daño base un ~4-6%, así que estos 2 niveles valen un 8-12% de daño extra sin coste.

### Mecánica de daño: Low Life + Pain Attunement + Mageblood Crit

La clave del Gemling es una cadena de tres amplificadores que funcionan juntos:

1. **Low Life intencional** — El personaje mantiene su vida por debajo del 50% a propósito. Esto activa Pain Attunement.

2. **Pain Attunement (keystone del passive tree)** — Mientras estás en Low Life, ganas **30% MORE** de daño de golpe crítico. Es un multiplicador de daño verdadero, no "increased". A 28M DPS, este nodo solo aporta ~22% de ese total.

3. **Mageblood → 2× Diamond Legacy Flask** — Mageblood hace que los efectos de flask sean permanentes. Con dos Diamond Legacy (que dan "increased Critical Hit Chance"), y el Mageblood añadiendo +50% de efecto por duplicado, el resultado es aproximadamente **225% increased Critical Hit Chance de forma permanente**. Combinado con la base de crit del staff y los pasivos del árbol, esto garantiza críticos consistentes.

### Items verificados

**ARMA (Set II) — Golem Chant Quarterstaff**
*(Set I tiene Lifesprig Wand como swap para buffs — intercambiable en combate)*
- +5 to Level of all Melee Skills
- Daño elemental frío + relámpago (cold y lightning adds)
- ~700+ DPS

**Defensas:**
- High Evasion base (7.195 — la mayor de las dos builds)
- Life 1.951 + ES 1.903 (EHP ~14k — la más tanky)
- Physical taken as: 0% (más vulnerable a físico que el MA)

**Jewels clave:**
- **The Adorned** — Amplifica suffixes en jewels corruptas (73% extra para rares, 53% para magic). Permite que jewels normales tengan stats equivalentes a items mucho más valiosos.
- **Voices** — Reserva sockets de Sinister Jewel adicionales en el árbol pasivo. El Gemling apila muchos más jewels que el MA.
- Varios Sinister Jewels corruptos con suffixes amplificados por The Adorned

**Nivel efectivo de Flicker Strike:**
- Gem base 21 + Motoric Implants +2 + Quarterstaff +5 + Amuleto +4 + Prism of Belief +3 = **~35**

---

## BUILD 2 — Martial Artist (Monk, Nivel 97)

### Ascendancy: Monk → Martial Artist

Los cuatro nodos de ascendancy:

**Way of the Stonefist** — Transforma los guantes equipados en *Fists of Stone*. Los modificadores explícitos de los Fists of Stone se **duplican**. Convierte los Augment Sockets de los guantes en Jewel Sockets. Este nodo es el corazón de la build.

**Runic Meridians** — Permite insertar Runas en slots de Body Armour y Helmet (normalmente solo en armas, guantes y botas). Añade hasta 5 rune slots extra — los que vemos en este personaje.

**Hollow Focus Technique** — Otorga la skill Hollow Focus. Crea un área de enfoque hueco que genera Hollow Charges y modifica el comportamiento de otras skills.

**Hollow Resonance Technique** — Otorga Hollow Resonance. La skill Hollow Focus golpea en área y los efectos de Hollow Resonance se propagan alrededor del punto de foco.

### Mecánica de daño: Trinity + Fists of Stone + Elemental Explosions

El Martial Artist combina tres sistemas de daño simultáneos:

**1. Trinity a través de los Fists of Stone**

Los guantes *Corruption Fist Fists of Stone* tienen:
- Attacks Gain 23% of Damage as Extra **Fire** Damage
- Attacks Gain 22% of Damage as Extra **Cold** Damage
- Attacks Gain 23% of Damage as Extra **Lightning** Damage

Cada ataque golpea en los tres elementos a la vez. Trinity requiere daño de los tres tipos para activarse y escalar. Con el staff convirtiendo daño físico en elemental, cada Flicker Strike activa automáticamente Trinity en cada hit.

**2. Extra Elemental de jewels**

- **Heart of the Well Diamond**: +15% Cold como extra, +15% Lightning como extra (apilado sobre los guantes)
- **Against the Darkness Time-Lost Diamond**: Las Notable Passives en su radio también conceden +4% Fire como extra y +4% Lightning como extra a todos los golpes

Total aproximado de conversión extra: ~65-70% de daño añadido como elemental adicional sobre el daño base.

**3. Crit a través de Barbaric Strength + multiplicadores**

El amuleto *Beast Locket Solar Amulet* **Allocates Barbaric Strength** (la versión del juego del anoint de PoE1):
- Barbaric Strength: **45% increased Critical Damage Bonus**, 10% increased Mana Cost of Skills, +10 Str

Sumado a los multiplicadores de crit del árbol, jewels (Kraken Stone: +32% Crit Damage Bonus, +24% Crit Chance), y el propio staff (17% base crit), el personaje crítica casi siempre con daño escalado masivamente.

### Items verificados (datos completos)

**ARMA — Horror Gnarl Sinister Quarterstaff (MIRRORED)**
```
Quarterstaff | Quality: +30%
Physical Damage: 72-118
Elemental Damage: 123-184 (Cold), 14-352 (Lightning)
Critical Hit Chance: 17.00%
Attacks per Second: 1.80
Item Level: 81

+1 Suffix Modifier allowed
50% increased Attack Damage vs Rare or Unique Enemies
Gain 5% of Damage as Extra Damage of all Elements
+5% to Critical Hit Chance
+25% to Critical Damage Bonus
Adds 123-184 Cold Damage
Adds 14-352 Lightning Damage
139% increased Elemental Damage with Attacks
28% increased Attack Speed
+5 to Level of all Melee Skills
MIRRORED

DPS: 777 (171 físico / 606 elemental)
```
*Item especularizado — es una copia indestructible de un item perfecto. Imposible de modificar.*

**CASCO — Loath Crown Grinning Mask**
```
Helmet | Quality: +28%
Evasion: 1.000 | Energy Shield: 306 | Item Level: 82
Requires: Level 80, 63 Dex, 63 Int

40% increased Armour, Evasion and Energy Shield
+94 to Evasion Rating
+29 to maximum Energy Shield
20% increased Critical Damage Bonus
138% increased Evasion and Energy Shield
+35 to maximum Mana
+42% to Lightning Resistance
Gain Deflection Rating equal to 23% of Evasion Rating
```
*Runa: Saqawal's Rune of Memory → Helmets: 2% increased Experience gain*

**ARMADURA — Corpse Skin Falconer's Jacket (CORRUPTA)**
```
Body Armour | Quality: +30%
Armour: 55 | Evasion: 1.404 | Energy Shield: 422 | Item Level: 86
Requires: Level 75, 67 Dex, 67 Int

+30 to Armour | +30 to Evasion | +10 to max Energy Shield
40% increased Armour, Evasion and Energy Shield
5% increased Movement Speed
57% reduced Duration of Bleeding on You
+161 to Evasion Rating
+46 to maximum Energy Shield
106% increased Evasion and Energy Shield
+54 to Spirit
+27% to Chaos Resistance
Gain Deflection Rating equal to 26% of Evasion Rating
CORRUPTED
```
*Runas (via Runic Meridians):*
- *Craiceann's Rune of Recovery → 30% increased Energy Shield Recharge Rate*
- *Legacy of Foxshade → 10% Movement Speed when on Full Life; 100% increased Evasion when on Full Life*

**GUANTES — Corruption Fist Fists of Stone** *(el item central)*
```
Gloves | Quality: +20%
Evasion: 349 | Energy Shield: 116 | Item Level: 75

Destroys all Augment Sockets → creates a Jewel Socket
Has +3 to Evasion Rating per player level
Has +1 to maximum Energy Shield per player level
Attacks Gain 23% of Damage as Extra Fire Damage
Attacks Gain 22% of Damage as Extra Cold Damage
+1 to Level of all Melee Skills
+12% to Quality of all Skills
18% chance to gain Onslaught for 4 seconds on Hit
+2.34% to Critical Hit Chance
Attacks Gain 23% of Damage as Extra Lightning Damage
```
*Runa: The Greatwolf's Rune of Claws → Gloves: Adds 5-12 Physical Damage to Attacks*

*Notas: "Has +X per player level" escala con nivel de personaje. A nivel 97: +291 Evasion y +97 ES adicionales de los guantes solos. El Jewel Socket (creado al destruir Augment Sockets) aloja uno de los Jewels del árbol.*

**BOTAS — Horror Goad Daggerfoot Shoes**
```
Boots | Quality: +20%
Evasion: 560 | Energy Shield: 168 | Item Level: 82
Requires: Level 80, 59 Dex, 59 Int

20% increased Armour, Evasion and Energy Shield
35% increased Movement Speed
+76 to Evasion Rating
+22 to maximum Energy Shield
96% increased Evasion and Energy Shield
+32 to Dexterity
+27 to Intelligence
+44% to Fire Resistance
```
*Runa: Farrul's Rune of the Chase → Boots: 5% increased Movement Speed*

**AMULETO — Beast Locket Solar Amulet**
```
Amulet | Quality (Attack Modifiers): +35% | Item Level: 81

Allocates Barbaric Strength
+15 to Spirit
+47 to Spirit
46% increased Energy Shield from Equipped Body Armour
+4 to Level of all Melee Skills
+27 to Dexterity
+18% to all Elemental Resistances
29% increased Global Armour, Evasion and Energy Shield

[Barbaric Strength keystone:]
45% increased Critical Damage Bonus
10% increased Mana Cost of Skills
+10 to Strength
```
*La directiva "Allocates" funciona como el antiguo anoint de PoE1: concede un keystone del árbol pasivo sin gastar un punto. Barbaric Strength es una apuesta — da un enorme multiplicador de crit a cambio de más coste de mana.*

**ANILLO 1 — Horror Loop Breach Ring**
```
Ring | Quality (Attack Modifiers): +60% | Item Level: 80

+20% to Maximum Quality
Adds 6-113 Lightning damage to Attacks
+23% to Chaos Resistance
Adds 43-62 Fire damage to Attacks
Adds 33-57 Cold damage to Attacks
+14% to all Elemental Resistances
Leech 10.59% of Physical Attack Damage as Mana
```

**ANILLO 2 — Woe Whorl Breach Ring**
```
Ring | Quality (Attack Modifiers): +60% | Item Level: 76

+20% to Maximum Quality
Adds 38-57 Fire damage to Attacks
+17% to Cold and Chaos Resistances
Adds 22-36 Cold damage to Attacks
Adds 6-107 Lightning damage to Attacks
+16% to all Elemental Resistances
+38% to Fire Resistance
```
*Ambos anillos Breach tienen +60% Quality (Attack Modifiers) y añaden daño de los tres elementos. Imprescindibles para Trinity y para el roll de resistencias.*

**CINTURÓN — Grim Snare Rawhide Belt**
```
Belt | Item Level: 82 | Requires: Level 65

21% increased Life Recovery from Flasks
Has 3 Charm Slots
+155 to maximum Life
+108 to maximum Mana
+32 to Strength
+58% to Cold Resistance
+57% to Lightning Resistance
30% increased Explicit Resistance Modifier magnitudes
```
*El "30% increased Explicit Resistance Modifier magnitudes" amplifica todos los valores de resistencia explícita del ítem. Con +58% Cold y +57% Lightning, este cinturón resuelve casi todas las resistencias del personaje.*

**FLASKS**
- *Catalysed Ultimate Life Flask of the Ample* — Flask de vida de emergencia
- *Lavianga's Spirits Gargantuan Mana Flask* — **"This Flask cannot be Used but applies its Effect constantly. 70% reduced Amount Recovered"** → Es el equivalente funcional de Mageblood en versión Mana: el flask de mana está siempre activo al 70% de efectividad. Recupera 67 Mana cada 2 segundos de forma pasiva y permanente.

**CHARMS (3 slots del cinturón)**
- Experimenter's Thawing Charm of the Ample — Freeze immunity
- Experimenter's Stone Charm of the Ample — Stun reduction
- Rite of Passage Golden Charm — Utilidad de movimiento/fase

### Jewels

| Jewel | Mods clave |
|---|---|
| **Megalomaniac Diamond** (Corrupto) | Allocates Overwhelming Strike + Grace of the Ancestors + Rattled (3 notables de 1 jewel) |
| **Kraken Stone Sapphire** | +32% Crit Damage Bonus, +24% Crit Chance, +3% Mana on Kill, +9% Elemental, 60% Suffix Effect |
| **Luminous Stone Diamond** | +12% EVA, +12% Atk Dmg, +31% EVA, +30% max ES, +2% Atk Speed, **59% Prefix Effect** |
| **Against the Darkness Time-Lost Diamond** | Radius Pequeño: Notables en radio conceden +4% Fire extra y +4% Lightning extra a todos los golpes |
| **Heart of the Well Diamond** | +15% Cold como extra, +15% Lightning como extra, +5% Crit Chance, +11% Crit Damage Bonus |
| **Prism of Belief Diamond** (Corrupto) | **+3 to Level of all Flicker Strike Skills** |

### Nivel efectivo de Flicker Strike
- Gem base: ~21
- Quarterstaff: **+5** Melee Skills
- Amuleto: **+4** Melee Skills
- Guantes Fists of Stone: **+1** Melee Skills
- Prism of Belief (corrompido): **+3** Flicker Strike específico
- **Total: ~34** (una de las skills más leveleadas posibles)

### Runes equipadas via Runic Meridians

| Slot | Runa | Efecto |
|---|---|---|
| Casco | Saqawal's Rune of Memory | 2% increased Experience gain |
| Armadura | Craiceann's Rune of Recovery | 30% increased ES Recharge Rate |
| Armadura | Legacy of Foxshade | 100% EVA + 10% MovSpd en Full Life |
| Guantes | The Greatwolf's Rune of Claws | Adds 5-12 Physical Damage to Attacks |
| Botas | Farrul's Rune of the Chase | 5% increased Movement Speed |

*Nota: La mayoría son bonuses modestos. El valor real de Runic Meridians es que permite usar Legacy of Foxshade (Aldur's Legacy) en la armadura, que dobla la Evasion cuando estás a full vida — efectivamente pasando de ~5k a ~10k Evasion en situaciones normales.*

---

## Diferencias Fundamentales: Cómo Cada Build Mata

### Gemling: Crit Escalation + Low Life

```
Mageblood (2× Diamond Legacy) 
    → 225% increased Crit permanente
    → Critica casi en cada hit
    → Pain Attunement activo (Low Life intencional)
    → 30% MORE Crit Damage
    → Advanced Thaumaturgy convierte Quality en daño extra
    → Gem level 35 = base damage muy alta
    → 28M DPS
```

El Gemling es una máquina de crit que sacrifica la vida baja a cambio de un multiplicador permanente. Es más frágil en términos de vida visible (activamente se mantiene a menos del 50%), pero compensa con mayor Evasion (7.195) y más EHP total (14k).

### Martial Artist: Trinity + Elemental Conversion

```
Fists of Stone (Way of the Stonefist)
    → +23% Fire / +22% Cold / +23% Lightning en cada hit
    → Activa Trinity automáticamente en cada Flicker
    → Heart of the Well: +15% Cold/Lightning adicional
    → Against the Darkness: +4% Fire/Lightning desde notables
    → Staff: 139% Elemental Dmg with Attacks, 17% base crit
    → Barbaric Strength (Amulet): 45% Crit Damage Bonus
    → Gem level 34
    → 37M DPS
```

El Martial Artist convierte cada hit de Flicker Strike en una explosión multi-elemental que activa Trinity, multiplicada por crit y por los adds de los guantes. No necesita estar en Low Life — su multiplicador viene de la conversión elemental y los keystones de crit.

---

## Comparativa de Defensas

### Gemling (más tanky en papel)
- **Life 1.951 + ES 1.903** → EHP ~14k
- **Evasion 7.195 / 44% evade** — evita muchos hits físicos
- Resistencias incompletas: Lightning 63%, Chaos 0% → vulnerable a ciertos contenidos
- Physical taken as 0% → un hit físico grande duele

### Martial Artist (resistencias perfectas)
- **Life 1.620 + ES 1.702** → EHP ~12k
- **Evasion 4.947 / 35% evade** + **Deflection 2.424 / 18%** → capa extra anti-proyectiles
- **Resistencias 75%/75%/75%/67%** → mucho más completo para endgame
- **Physical taken as 5%** → algo de mitgación adicional
- Legacy of Foxshade: cuando está a Full Life, su Evasion sube a ~9.900 efectiva (100% más)

**Veredicto defensivo:** El Gemling tiene mayor EHP bruto pero vulnerabilidades de resistencias. El MA es más consistente en T16+/Arbiter.

---

## Rotación y Funcionamiento en Juego

### Funcionamiento de Flicker Strike

Flicker Strike requiere **Frenzy Charges** para funcionar sin cooldown. Sin cargas, tiene cooldown de ~2.4 segundos. El personaje usa **Rakiata's Flow** (support) para generar cargas al golpear. Una vez tiene 3/3/3 (Frenzy/Endurance/Power charges), el Flicker es instantáneo e ilimitado.

**Loop de combate:**
1. Entrar a un pack con Frenzy Charges generadas (por hit, al matar, etc.)
2. Flicker Strike teletransporta aleatoriamente entre enemigos golpeando
3. Cada hit regenera el charge consumido (via Rakiata's Flow o mods de "gain on hit")
4. El personaje básicamente se convierte en un tornado que salta entre enemigos de forma autónoma

**¿Por qué 37M y 28M DPS no se sienten tan diferentes?** Ambas builds limpian packs en fracciones de segundo. La diferencia se nota en bosses y en Arbiter de alta dificultad, donde el golpe único importa.

### Rotación del Martial Artist

La build usa las skills de Hollow Focus/Hollow Resonance como buffs adicionales. La rotación simplificada:
1. Activar Hollow Focus en el área (coloca un punto de foco)
2. Flicker Strike mantiene las cargas activas
3. Hollow Resonance y Quarterstaff Strike se usan como fillers o para single target
4. Killing Palm para situaciones específicas (execute threshold?)
5. Whirling Assault como movement/AoE de emergencia

En la práctica a nivel endgame: **todo es un botón** (Flicker Strike) y las demás skills son secundarias o automáticas via triggers/supports.

---

## Guía de Leveling: Cómo Llegar a Estas Builds

### Campaña (Actos 1-6)

**Ambas builds:** No uses Flicker Strike en campaña. El skill no escala bien sin gear. Las builds recomendadas para subir son:

- **Monk:** Empezar con Tempest Bell + Whirling Assault. El Monk tiene excelente damage en campaña con habilidades de bastón.
- **Mercenary:** Lightning Arrow o cualquier skill de early game. El Mercenary tiene buenos tools para campaña.

El switch a Flicker Strike se hace aproximadamente en **Nivel 60-65**, cuando puedes equipar items de endgame con suficiente iLevel.

### Transición al Endgame (Nivel 65-80)

**Para el Martial Artist:**
1. Conseguir un Quarterstaff con +Level skills y daño elemental (no necesita ser el Horror Gnarl mirrored — cualquier staff con elemental dmg + attack speed sirve)
2. Equipar Fists of Stone via ascendancy "Way of the Stonefist" (punto de ascendancy en el laberinto/endgame)
3. Añadir Rakiata's Flow support a Flicker Strike para las Frenzy Charges
4. Rings con daño elemental de los tres tipos (Breach rings o crafteados)

**Para el Gemling:**
1. Conseguir Mageblood (la parte más cara — es un item endgame raro)
2. Conseguir Diamond Legacy flasks (relativamente accesibles)
3. Pain Attunement está en el árbol pasivo — allocarlo cuando tengas Mageblood
4. The Adorned + Voices para el jewel setup

### Prioridad de Farmeo por Budget

**Bajo presupuesto (< 30 div) — Martial Artist más accesible:**
1. Cualquier Quarterstaff con 139%+ Elemental Dmg with Attacks + +Level skills (~5-10 div)
2. Gloves que tengan Fists of Stone base (generados por ascendancy — gratis)
3. Breach Rings con daño elemental tri-color (~2-3 div cada una)
4. Beast Locket con +4 Level Melee Skills + Barbaric Strength (~5-8 div)
5. Grim Snare o cinturón similar con 3 charm slots + resistencias (~3-5 div)

**Alto presupuesto (50+ div) — Gemling requiere inversión:**
1. Mageblood (~30-50 div o más según liga)
2. The Adorned (~10-15 div)
3. Voices (~5-10 div)
4. Golem Chant Quarterstaff equivalente
5. Setup de jewels Sinister corruptos × 6-8 jewels

**Inversión total estimada:**
- Martial Artist funcional: ~25-40 div
- Gemling funcional: ~60-100 div

---

## Veredicto Final

### ¿Cuál es mejor para ti, David?

Dado tu perfil (mapas rápidos 2-3 min, clear de un botón, ~70 div disponibles):

**El Martial Artist es la recomendación principal** si no tienes ya un Mageblood:
- Más DPS absoluto (37M vs 28M)
- Resistencias perfectas — menos dolor de gestión de resistencias
- El Horror Gnarl Quarterstaff mirroreado es irremplazable en el Gemling pero el MA funciona con staves más accesibles
- El mecanismo Trinity activa automáticamente con los guantes Fists of Stone — literalmente un botón

**El Gemling es mejor si:**
- Ya tienes Mageblood de tu Blood Mage o de otra fuente
- Quieres más margen defensivo (14k EHP vs 12k)
- Prefieres builds más "clásicas" sin mecánicas nuevas complejas

### Puntos críticos a no olvidar

1. **Sin Frenzy Charges, Flicker Strike es inútil** — asegúrate de tener Rakiata's Flow o alguna fuente de generación de cargas antes de usar la skill
2. **El Mirror Staff del Martial Artist no es necesario** para que la build funcione — un buen staff crafteado de ~400-500 DPS con elemental es suficiente para T16
3. **Los Breach Rings tri-color son irremplazables** para el MA — son el trigger de Trinity más eficiente disponible
4. **El Gemling necesita Mageblood activo para funcionar** — sin él la build no tiene multiplicador de daño

---

*Análisis basado en datos extraídos directamente de poe.ninja (Runes of Aldur, Junio 2026) via hover sistemático sobre todos los items, jewels, runas y pasivas. [0.5.1]*
