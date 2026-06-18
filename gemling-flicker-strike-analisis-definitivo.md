# Gemling Legionnaire — Flicker Strike: Análisis Definitivo
### Parche 0.5/0.5.1 · Liga Runas de Aldur · Personaje: 二营长张大彪
**DPS verificado: 28.000.000** · Nivel 90 · Evasión + Low Life

---

## 0. ¿Qué hace este personaje?

Mercenario (Gemling Legionnaire) con Flicker Strike como habilidad principal. La mecánica central:

1. Acumula Power Charges usando skills de combo
2. Activa **Charged Staff** para cargar el arma con relámpago
3. **Flicker Strike** consume TODOS los Power Charges de golpe, teletransportándose a cada enemigo cercano 2 veces por carga a una velocidad de 285% más que la base
4. Con 5-6 cargas, el personaje es básicamente un rayo moviéndose por el mapa

La velocidad de movimiento del build es explosiva porque:
- Mageblood (Legacy of Quicksilver permanente)
- 35% en botas base
- +5% Rune en botas
- Wind Dancer (hasta 30% más Evasión = también afecta desplazamiento indirectamente)
- El propio Flicker Strike como movilidad entre packs

---

## 1. El Mecanismo de Low Life — Explicación Completa

### ¿Cómo se queda siempre en vida baja?

**Trinity + Atziri's Communion**

**Trinity** (100 Spirit de reserva base) tiene soportado **Atziri's Communion**:

> "Supported Persistent Skills Reserve a percentage of your maximum Life equal to 66% of base Spirit Reservation"

Matemática exacta:
- Trinity: 100 Spirit de reserva base
- Con Atziri's Communion: reserva **66% del máximo de vida** en lugar de Spirit
- Vida total del personaje: ~1.951 HP
- 66% × 1.951 = **1.287 HP reservados permanentemente**
- HP disponible real: 1.951 − 1.287 = **664 HP = 34% del máximo**

**Low Life = por debajo del 35% de vida máxima.** El personaje está permanentemente a 34% → permanentemente en Low Life. Es la configuración base del build, no un riesgo a gestionar.

Además, **Eternal Rage** (Level 20) tiene soportado **Direstrike II**:
> "Deal 70% increased Attack Damage while on Low Life while a Supported Skill is active"

Eternal Rage también tiene **Precision I** (+30% Accuracy mientras está activo). Eternal Rage cuesta 100 Spirit normal (no Life), y regenera 5 Rage por segundo mientras está activo en ambos sets de arma. Esto convierte Low Life de "condición de riesgo" a "condición de buff de daño permanente".

---

### ¿Por qué Low Life es BUENO aquí?

Tres capas de beneficio simultáneo:

**1. Pain Attunement (Keystone del árbol)**
> "30% less Critical Damage Bonus when on Full Life / **30% MORE Critical Damage Bonus when on Low Life**"

30% MORE Crit Damage es multiplicativo. En un build de Flicker Strike donde el 100% de los golpes son crits, es una multiplicación directa de todo el DPS.

**2. Legacy of Starkonja's Head (Runa en el casco)**
> "Helmets: **100% increased Global Evasion Rating when on Low Life** / 5% of Damage from Hits is taken from your Damageable Companion's Life before you"

100% increased = dobla la Evasion Rating entera. Si tienes 50.000 Evasion base, pasa a 100.000 = prácticamente inalcanzable para la mayoría de ataques. Esto convierte Low Life en la condición defensiva más fuerte posible.

**3. Direstrike II** (ya mencionado): 70% increased Attack Damage → daño extra permanente.

**Resumen:** estar en Low Life permanente activa simultáneamente +30% MORE Crit Damage, +100% Evasion, y +70% increased Attack Damage. Es el estado de MAYOR poder del personaje, no de mayor riesgo.

---

### ¿Cómo sobrevive con 664 HP efectivos?

Las capas defensivas apiladas:

1. **Evasión masiva**: ~50k+ Evasion base × 2 (Starkonja) = ~100k Evasion. Con Wind Dancer activo (+30% more Evasion en 3 stages) y Virtuous Barrier (Dex Motes = +5% Eva/ES/Armour por mote, hasta 9 motes = +45%). Probabilidad de evitar golpes muy alta.

2. **Ghost Dance**: Genera Ghost Shrouds cada ~10s (máximo 3). Al recibir un golpe, un Shroud se consume y **regenera ES = 2% de tu Evasion Rating por segundo**. Con 100k Evasion, eso son 2.000 ES por segundo mientras el efecto está activo.

3. **Olroth's Resolve Life Flask**: "Regenerate 3.3% of maximum Runic Ward per second during Effect" + "**Gain Guard equal to Current Runic Ward for 10 seconds when Effect ends**". Las guantes Runeforged tienen Runic Ward; usar la vida flask primero regenera ese Ward y luego lo convierte en una capa de Guard temporal.

4. **5% daño al compañero**: La runa de Starkonja también redirige el 5% de los golpes directamente a un compañero "dañable" (de la ascendancy Essence of Virtue → Virtuous Barrier genera un compañero/barrera).

5. **Rite of Passage**: Se activa automáticamente al matar un Raro o Único → "Possessed by Spirit Of The Cat for 20 seconds" → buffs de evasión/velocidad.

---

## 2. Mageblood — Qué es y Cómo Funciona

**Mageblood es el CINTURÓN**, no un flask. Es unique, y el texto completo verificado es:

```
Mageblood — Utility Belt
Item Level: 75 | Requires: Level 55
Has 2 Charm Slots
20% of Flask Recovery applied Instantly
Legacy of Diamond
Legacy of Jade
Legacy of Quicksilver
Legacy of Diamond
All Mage's Legacies have 50% increased effect per duplicate Mage's Legacy you have
```

### Las 4 Mage's Legacies activas permanentemente:

El cinturón tiene 4 efectos de "Legacy" permanentemente activos (equivalen a tener 4 flasks de utilidad siempre encendidos):

| Legacy | Efecto base | Duplicado | Efecto final |
|--------|-------------|-----------|--------------|
| Legacy of Diamond | Crit Hit Chance | Sí (×2) | +50% efecto adicional |
| Legacy of Diamond | Crit Hit Chance | Sí (×2) | +50% efecto adicional |
| Legacy of Jade | Evasion Rating | No | Efecto base |
| Legacy of Quicksilver | Movement Speed | No | Efecto base |

Los dos **Legacy of Diamond** son duplicados entre sí → cada uno recibe +50% de efecto. Con dos Diamonds activos, el bonus de Critical Hit Chance es sustancial y permanente (sin necesidad de gestionar flasks).

**"Diamond Legacy Flask"** no existe como ítem separado. Era simplemente el nombre visual de los efectos del Mageblood en la interfaz de poe.ninja.

---

## 3. Rotación Exacta

### Rotación de Mapping (packs de mobs)

**Hit and Run en Flicker Strike cambia todo el playstyle:**

> **Hit and Run**: "Skills become usable after you have moved 10 metres. Become unusable after use. 40% more Skill Speed."

Flicker Strike NO es spammable. Después de cada uso se bloquea hasta que hayas movido 10 metros. A cambio cada uso es 40% más rápido y brutal. El estilo de juego es literalmente "entra, limpia el pack, sal, recarga, repite".

**El motor de cargas está en Whirling Assault** (Culmination II + Ailith's Chimes + Charge Profusion II):
- Quarterstaff Strike (**Practiced Combo**: 40% chance extra de Combo por hit) y otros ataques melee acumulan Combo en Whirling Assault de fondo mientras te mueves
- Usas **Whirling Assault** → expende todo el Combo → Ailith's Chimes: 25% chance × 10 Combo = ~2.5 Power Charges + Charge Profusion II (30% extra) = ~3 cargas por ciclo
- Whirling Assault también tiene **Efficiency II** (40% less cost) y **Mana Leech** (sustain de maná en el proceso)

```
[SET I — solo si mana crítico entre zonas]
  Mana Drain (leech 378 Mana, cost 0)

[SET II — LOOP DE MAPEADO]

MOVIMIENTO ENTRE PACKS:
  → Quarterstaff Strike (Practiced Combo) + Tempest Flurry en ruta
    → acumulan Combo en Whirling Assault de fondo
  → Al tener Combo lleno: Whirling Assault → genera ~3 Power Charges + gap-close

  OPCIONALMENTE antes de pull importante:
  → Charged Staff → consume TODAS las cargas → activa Lightning buff en arma
    (1-27 Lightning damage per charge consumed, duración 6s × cargas = ~18-30s)
    → Perpetual Charge (support en Charged Staff): 25% chance de NO consumir cada carga
    → Algunas cargas sobreviven para el primer Flicker

AL ENTRAR EN PACK (tienes Power Charges):
  → Flicker Strike → BURST → teleporta 2 veces × carga consumida × 285% más velocidad
    → Rakiata's Flow: resistencias del enemigo INVERTIDAS (30% res → -30% = 30% más daño)
    → Elemental Armament II: 25% more Elemental Attack Damage
    → Concentrated Area: 30% more Area Damage (50% less AoE — cada hit más potente)
    → Elemental Focus: 25% more Elemental Damage (sin ailments)
    → Flicker se BLOQUEA (Hit and Run — necesitas mover 10m)

POST-PACK:
  → Te mueves al siguiente pack (10m naturales en cualquier mapa)
  → Quarterstaff Strike / Tempest Flurry en ruta → acumulan Combo en Whirling Assault
  → Whirling Assault al llegar → nuevas Power Charges
  → Flicker Strike en siguiente pack → ciclo completo
```

### Rotación Boss / Single Target

El boss es donde más se nota la diferencia porque Hit and Run obliga a moverte 10m entre usos de Flicker. En una arena cerrada esto es gestión activa:

```
PRE-PULL:
1. Mana Drain (Set I) si es necesario, swap a Set II
2. Quarterstaff Strike × varios mientras te acercas → Combo en Whirling Assault
3. Whirling Assault → genera Power Charges máximas (5-6)
4. Charged Staff → consume TODAS las cargas → Lightning buff enorme en arma
   (Perpetual Charge: algunas cargas sobreviven)

LOOP DE DAÑO EN BOSS:
5. Flicker Strike → burst inicial → se bloquea (Hit and Run)
6. Muévete 10m por la arena mientras:
   - Tempest Flurry × 3 hits → 4º golpe = Shocking bolt → Shock en boss
   - Whirling Assault → genera nuevas cargas
   - Si Charged Staff expiró: vuelve a acumular cargas y activarlo
7. Flicker Strike de nuevo cuando tienes cargas y has movido 10m
8. Repite

DEFENSAS ACTIVAS durante boss:
- Wind Dancer se activa solo (stages de Evasión, Gale Force al recibir golpe)
- Ghost Dance regenera ES en cada golpe recibido
- Olroth's Resolve manualmente en situación crítica → Guard = Ward actual
- Rite of Passage se activa automáticamente al matar
```

---

## 4. Inventario Completo — Ítem por Ítem

### Set II — Daño (Arma Principal)

**Golem Chant Sinister Quarterstaff** *(2H, iLevel 82)*
```
Physical Damage: 498-842
Critical Hit Chance: 16.96%
Attacks per Second: 1.80
DPS: 1.206
─────────────────────────────
+1 Suffix Modifier allowed           ← Serle's Triumph (socket-bound augment)
-20% to all Elemental Resistances    ← Idol of the Sycophant (weapon augment)
Gain 20% of Damage as Extra Damage of a random Element   ← mismo Idol
Gain 5% of Damage as Extra Damage of all Elements        ← Saqawal's Rune of the Sky
28% increased Attack Speed
25% to Critical Damage Bonus
258% increased Physical Damage
Adds 52 to 90 Physical Damage
+184 to Accuracy Rating
+4.96% to Critical Hit Chance
+5 to Level of all Melee Skills
```
*Nota: El "+1 Suffix Modifier allowed" (Serle's Triumph) es lo que permitió craftear el +5 Level of all Melee Skills como suffix adicional. Socket-bound = no se puede reemplazar.*

### Set I — Swap de Utilidad

**Lifesprig Attuned Wand**
- Concede skill: Mana Drain (Level 19, leech 378 Mana, cost 0)
- Utility puro: se usa solo para recuperar maná entre encuentros

**Dionadair Shield (Splintered Tower Shield)**
- Concede skill: Raise Shield
- Double Stun Threshold mientras escudo levantado
- Utility defensivo: bloquea 100% de hits mientras está activo

---

### Casco

**Corruption Horn Runeforged Freebooter Cap** *(iLevel alto, Runeforged)*
```
34% increased Critical Hit Chance
15% increased Critical Damage Bonus
+204 to Evasion Rating
137% increased Evasion Rating
+46 to maximum Life
+36 to Intelligence
Allocates Zarokh's Gift                    ← Jewel Socket en el árbol
Raven-Touched                              ← del Raven-Touched Shard (socket-bound augment)
─────────────────────────────
RUNA: Legacy of Starkonja's Head (Aldur's Legacy)
  → Helmets: 100% increased Global Evasion Rating when on Low Life
  → 5% of Damage from Hits is taken from your Damageable Companion's Life before you
```

---

### Armadura Corporal

**Storm Shroud Falconer's Jacket** *(Runeforged)*
```
[mods base no capturados completamente]
+45% to [Elemental Resistance — parcialmente capturado]
─────────────────────────────
AUGMENTS:
  Rune of Foundations: +30 Armour, +30 Evasion Rating, +10 maximum Energy Shield
  Idol of Eramir: Skills have 10% chance to not remove Charges but still count as consuming them
```
*El "10% chance no consume charges" es crítico para Flicker Strike: extiende su duración eficaz al preservar Power Charges aleatoriamente.*

---

### Guantes

**Spirit Talons Runeforged Sirenscale Gloves** *(Runeforged)*
```
Adds elemental damage to Attacks
+2 to Level of all Melee Skills
[otros mods — Runeforged = tiene Runic Ward]
─────────────────────────────
AUGMENTS:
  Idol of Syrrius: 8% increased Attack Speed
  The Greatwolf's Rune of Claws: Adds 5 to 12 Physical Damage to Attacks
```
*Runeforged = tiene Runic Ward. Olroth's Hubris (support en Flicker Strike) hace que Flicker Strike cueste Runic Ward adicional y añada daño físico y frío igual al 15% del coste de Ward.*

---

### Botas

**Gale Urge Sekhema Sandals**
```
35% increased Movement Speed
[mods de Augment Items effect]
─────────────────────────────
AUGMENT: Farrul's Rune of the Chase: 5% increased Movement Speed
```
Total movement speed base del slot: 35% + 5% = 40%.

---

### Cinturón

**Mageblood** *(ver Sección 2 para detalle completo)*
```
Has 2 Charm Slots
20% of Flask Recovery applied Instantly
Legacy of Diamond (×2, 50% increased effect cada uno por ser duplicados)
Legacy of Jade
Legacy of Quicksilver
```

---

### Amuleto

**Torment Torc Absent Amulet** *(Quality Attack: +50%, iLevel 79)*
```
Allocates Paragon                        ← Notable del árbol pasivo
  Paragon grants: +5% to Quality of all Skills, +5 to all Attributes
Grants Skill: Level 20 Eternal Rage      ← LA CLAVE del Low Life mechanic
-1 Prefix Modifier allowed
-1 Suffix Modifier allowed
+5% to Quality of all Skills             ← propio del amulet
+50 to Spirit
+4 to Level of all Melee Skills
29% increased Global Armour, Evasion and Energy Shield
```
**Total Quality bonus a todas las skills**: +5% (amulet) + +5% (Paragon) = **+10% de calidad a TODAS las skills**.

Con **Advanced Thaumaturgy** (ascendancy): "Gem Quality grants Socketed Skills an additional effect" → el +10% extra de quality se convierte en +10% del bonus adicional de cada skill (por ejemplo, para Flicker Strike: +10% más de "more Critical Hit Chance").

---

### Anillos

**Rune Nail Refined Breach Ring** *(Quality Attack: +75%, iLevel 82)*
```
+25% to Maximum Quality
Adds 7 to 124 Lightning damage to Attacks
Adds 36 to 63 Cold damage to Attacks
Adds 50 to 78 Fire damage to Attacks
+45% to Fire Resistance
+45% to Cold Resistance
+45% to Lightning Resistance
```

**Kalandra's Touch Ring** *(iLevel 78)*
```
Reflects opposite Ring
Mirrored
```
→ Copia exacta de todos los mods del Breach Ring. Efecto real: el personaje tiene **el doble** de todo el daño elemental añadido y el doble de las resistencias del ring (stackeadas como si fueran dos anillos idénticos).

---

### Flasks

**Olroth's Resolve Ultimate Life Flask** *(Quality: +20%, iLevel 81)*
```
Recovers 1.104 Life over 3 Seconds
Consumes 20 of 75 Charges on use
100% increased Charges per use
Regenerate 3.3% of maximum Runic Ward per second during Effect
Gain Guard equal to Current Runic Ward for 10 seconds when Effect ends
```
Uso: activarlo cuando el Ward de las guantes está alto → al terminar el efecto se convierte en Guard temporal = capa extra de absorción.

**Lavianga's Spirits Gargantuan Mana Flask** *(Quality: +20%, iLevel 80)*
```
Recovers 62 Mana every 2 Seconds
This Flask cannot be Used but applies its Effect constantly
72% reduced Amount Recovered
```
→ Flask de maná pasivo permanente. No requiere activación, recupera 62 maná cada 2 segundos automáticamente.

---

### Charm

**Rite of Passage Golden Charm** *(iLevel 80)*
```
15% increased Rarity of Items found
Used when you kill a Rare or Unique enemy
Possessed by Spirit Of The Cat for 20 seconds on use
```
Activa automáticamente al matar Rare o Unique. Spirit of the Cat = buffs de Evasión/velocidad, se activa exactamente cuando más lo necesitas (post-kill en el boss).

*Nota: el cinturón tiene 2 Charm Slots y el árbol pasivo incluye Valley of the Titans (+1 Charm Slot adicional). Puede haber 1-2 charms adicionales no capturados en el dump de DOM.*

---

## 5. Skills — Setup Completo

### Habilidades Activas de Daño

**Flicker Strike** *(Level 21: 20 base + 1 Corruption · Quality +23% · Twice Corrupted)*
```
Cost: 92 Mana | Attack Speed: 50% of base | Attack Damage: 352%
Requires: Quarterstaff
Effect: Teleport to a enemy and Strike them. Consumes Power Charges for 
        additional teleporting Strikes on nearby enemies.
─
23% more Critical Hit Chance          ← Advanced Thaumaturgy: Quality como efecto adicional
Teleports and Strikes 2 additional times per Power Charge (285% more Attack Speed)
You cannot gain Power Charges while using this Skill
Twice Corrupted
─
Distribución de daño: Lightning 26% | Fire 26% | Physical 25% | Cold 23%
```

**Supports en Flicker Strike (verificados):**
- **Rakiata's Flow** (Lineage): "Hits treat Enemy Monster Elemental Resistance values as inverted" → enemigo con 30% res pasa a -30% = 30% más daño elemental. El multiplicador de DPS más importante del build.
- **Elemental Armament II**: 25% more Elemental Attack Damage
- **Hit and Run**: Skills become usable after moving 10m, unusable after use, 40% more Skill Speed → define el playstyle
- **Concentrated Area**: 30% more Area Damage, 50% less Area of Effect → cada hit más potente
- **Elemental Focus**: 25% more Elemental Damage, cannot inflict Elemental Ailments

**Charged Staff** *(Level 21/23 · Quality +23% · Twice Corrupted)*
```
Cost: 72 Mana | Cast Time: 0.75s | Requires: Quarterstaff
Effect: Consume all Power Charges → charge Quarterstaff with electricity
Buff: 1 to 27 Added Quarterstaff Attack Lightning damage per Power Charge Consumed
     Buff duration: 6 seconds per Power Charge Consumed
28% increased Skill Effect Duration (from Quality effect)
```
**Supports en Charged Staff (verificados):**
- **Vorana's Siege** (Lineage): 35% increased AoE + 20% more Damage vs Isolated targets
- **Prolonged Duration II**: 35% more Skill Effect Duration (extiende el buff del Charged Staff)
- **Perpetual Charge**: 25% chance de NOT remove Charges but still consume → algunas cargas sobreviven a Charged Staff para Flicker
- **Elemental Armament II**: 25% more Elemental Attack Damage
- **Dialla's Desire** (Lineage): +1 Level + +5% Quality + 90% cost multiplier

*Con 5 Power Charges: +5 to 135 Added Lightning damage, buff dura 25s (×1.35 Prolonged) = ~34s efectivos.*

**Tempest Flurry** *(Level 22: 20 + 1 Corruption + 1 Support · Quality +23% · Twice Corrupted)*
```
Cost: 43 Mana | Attack Speed: 140% of base | Attack Damage: 155%
Requires: Quarterstaff
Normal Strikes: 60% Physical→Lightning, +0.8m range
Third Strike: 145% damage, 35% less Attack Speed, ×3 hits
Fourth Strike: 464% damage, 45% less Attack Speed, 100% Physical→Lightning, 
               100% more Shock chance, 100% increased Shock Magnitude
```
*El Cuarto Hit (Final Strike) es un bolt devastador que casi garantiza Shock. Con Herald of Thunder activo, matar un Shocked enemy dispara lightning bolts en los siguientes 6 hits.*

**Whirling Assault** *(Level 21: 20 + 1 Corruption · Quality +23% · Twice Corrupted)* — **EL MOTOR DE CARGAS**
```
Cost: 136 Mana | Attack Speed: 85% of base | Attack Damage: 176%
+1s Total Attack Time | 23% increased Attack Speed | +1.4m Melee Strike Range
21% more Area of Effect
```
**Supports en Whirling Assault (verificados):**
- **Culmination II**: Whirling Assault gana Combo cuando otros Melee Attacks golpean. Al usar Whirling Assault expende todo el Combo → 4% more Damage per Combo expended (hasta 10 Combo = 40% more Damage)
- **Ailith's Chimes** (Lineage): 25% Surpassing chance de ganar Power Charge por cada Combo expended → con 10 Combo: ~2.5 Power Charges esperadas
- **Charge Profusion II**: 30% chance de carga extra al ganar cada carga
- **Efficiency II**: 40% less Cost (reduce el coste de 136 Mana a ~82 Mana)
- **Mana Leech**: Leech 8% Physical Attack Damage as Mana

**Quarterstaff Strike** *(Level 20)* — **GENERADOR DE COMBO**
```
Cost: 0 Mana | Attack Damage: 312%
```
**Supports en Quarterstaff Strike (verificados):**
- **Blind II**: Blinda enemigos on hit (reducen chance de golpear)
- **Bounty II**: 100% more Flask + Mana Flask + Charm charges on kill → sustain de flasks
- **Rapid Attacks II**: 25% increased Attack Speed
- **Magnified Area II**: 45% increased Area of Effect
- **Practiced Combo**: 40% chance to build an ADDITIONAL Combo on Hit → **acumula Combo en Whirling Assault muy rápido**

---

### Buffs Persistentes (Aura equivalentes)

**Eternal Rage** *(Level 20 · 100 Spirit reserva → convertido a 66% Life reserva por Atziri's Communion)*
```
While active: Regenerate 5 Rage per second
Must be active in BOTH Weapon Sets
─
Supports: Atziri's Communion + Direstrike II
  - Atziri's Communion: reserva 66% de max Life en lugar de Spirit
  - Direstrike II: 70% increased Attack Damage while on Low Life (+40 Spirit reserva adicional)
```

**Herald of Ice** *(Level 21: 20 + 1 Corruption · Quality +23% · Twice Corrupted)*
```
Reservation: 30 Spirit
Effect: Shattering an enemy with a non-Herald Attack Hit → icy explosion
        100% Physical→Cold conversion en la explosión
```
**Supports en Herald of Ice (verificados):**
- **Magnified Area II**: 45% increased Area of Effect (mayor radio de explosión al Shatter)
- **Armour Break III**: Break Armour = 20% of Physical Damage dealt. 20% chance Endurance Charge on Full Break
- **Armour Explosion** (trigger): al Fully Break Armour → explosión de fuego (30% de Default Attack Damage, 100% Phys→Fire)
- **Elemental Armament II**: 25% more Elemental Attack Damage
- **Olroth's Hubris** (Lineage — Runic Infusion): Physical damage contributes to Freeze buildup. Herald costs 20% max Runic Ward extra. Adds Cold + Physical damage = 15% of Ward cost each

**Herald of Thunder** *(Level 22: 20 + 1 Corruption + 1 Support · Quality +23% · Twice Corrupted)*
```
Reservation: 30 Spirit
Effect: Killing Shocked enemies → lightning bolts on next 6 Attack Hits
Soporte: Lightning Mastery (+1 Level to Lightning Skills)
```

**Trinity** *(Level 21/23 · Quality +23% · Twice Corrupted)* — **MECANISMO DE LOW LIFE**
```
Reservation: 100 Spirit → con Atziri's Communion: reserva 66% de max Life en su lugar
Effect: 7% more Elemental Damage per 30 Affinity of any type
        17% increased Skill Speed while total Affinity > 250
Gana Affinity del elemento más alto dañado en cada hit
```
**Supports en Trinity (verificados):**
- **Atziri's Communion** (Lineage): convierte Trinity de Spirit reservation a Life reservation = **66% de max Life reservado permanentemente** = Low Life permanente
- **Cold Mastery**: +1 to Level of Supported Cold Skills
- **Uhtred's Augury**: +2 to Level if exactly 2 other Supports (Cold Mastery + Atziri's Communion = 2) → +2 niveles

*Con daño elemental balanceado (26% Lightning, 26% Fire, 25% Physical, 23% Cold), Trinity acumula Affinity rápidamente en Flicker Strike. El multiplicador escala por encima del 50% de daño elemental extra en combate sostenido.*

**Eternal Rage** *(Level 20)*
```
Reservation: 100 Spirit
Effect: Regenerate 5 Rage per second while active
Must be active in BOTH Weapon Sets
```
**Supports en Eternal Rage (verificados):**
- **Direstrike II**: 70% increased Attack Damage while on Low Life while Eternal Rage is active (+40 Spirit extra)
- **Precision I**: 30% Increased Accuracy Rating while active (+10 Spirit extra)

**Ghost Dance** *(Level 21/23 · Quality +23% · Twice Corrupted)*
```
Reservation: 30 Spirit
23% increased Reservation Efficiency (del Quality effect vía Advanced Thaumaturgy)
Ghost Shrouds: máximo 3, uno nuevo cada ~9.8s
Al recibir un golpe: consume Shroud → Regenerate ES = 2% of Evasion Rating/s
```
**Supports en Ghost Dance (verificados):**
- **Cooldown Recovery II**: 30% increased Cooldown Recovery Rate (reduce el tiempo entre Shrouds)
- **Uhtred's Omen**: +2 Level if exactly 1 other Support (Cooldown Recovery II = 1) → +2 niveles

**Wind Dancer** *(Level 21/23 · Quality +23% · Twice Corrupted · trigger)*
```
Reservation: 30 Spirit
Buff: Gana 1 stage cada ~1s, máximo 3 stages
      10% more Evasion Rating per stage (máximo +30% more Evasion)
Al ser golpeado: consume todos los stages → Gale Force (knockback + AoE)
```
**Support en Wind Dancer (verificado):**
- **Uhtred's Exodus**: +3 Level if NO other Supports (es el único support) → +3 niveles

**Virtuous Barrier** *(Level 20 · de Essence of Virtue ascendancy)*
```
Gana un Mote aleatorio (Str/Dex/Int) cada 1.52s
Máximo de cada tipo: 3 + nº de skills que requieren ese atributo
  (Single-Attribute Skills = el doble de máximos)
Str Mote: 2% more max Life
Dex Mote: 5% more Armour/Evasion/Energy Shield
Int Mote: 5% more Life Regen + 5% more Mana Regen
```
*Con muchas skills que requieren Dex (la mayoría), máximo de Dex Motes es alto → potencial +45% más Eva/ES/Armour sólo de esta skill.*

---

## 6. Gemas de Ascendancy (4 Nodos + Keystone)

**Pain Attunement** *(Keystone)*
> 30% less Critical Damage Bonus when on Full Life  
> **30% MORE Critical Damage Bonus when on Low Life**

**Advanced Thaumaturgy**
> Gem Quality grants Socketed Skills an additional effect  
> (Flicker Strike Quality 23% + 10% extra = 33% → 33% more Critical Hit Chance adicional)

**Essence of Virtue**
> Grants Skill: Virtuous Barrier (el sistema de Motes)

**Gem Studded** *(por color de support más numeroso — en este build: Dex = verde)*
> Green (Dex) supports: 40% less Movement Penalty while using Skills

**Motoric Implants**
> +2 to Level of all Skills with Dexterity requirement  
> (aplica a Flicker Strike, Whirling Assault, Tempest Flurry, etc.)

---

## 7. Joyas

### Especiales (no substituibles)

**Prism of Belief** *(Diamond Jewel, Limited to: 1)*
> +3 to Level of all Flicker Strike Skills  
> Corrupted

**The Adorned** *(Diamond Vaal Jewel, Limited to: 1)*
> 53% increased Effect of Jewel Socket Passive Skills containing Corrupted Magic Jewels  
> 73% increased Effect of Jewel Socket Passive Skills containing Corrupted Rare Jewels

**Voices** *(Sapphire Jewel, Limited to: 1)*
> Allocates 2 Sinister Jewel Sockets  
> Corrupted  
> (desbloquea 2 slots adicionales específicamente para Emerald Jewels corruptas)

### Las 12 Emerald Jewels Corruptas (Sinister)

Todas con Quality +20% (Attack Modifiers) y **Corrupted**. El patrón se repite:
```
28% increased Critical Hit Chance for Attacks
7% increased Attack Speed
35% increased Critical Damage Bonus for Attack Damage
18% increased Attack Damage (o variantes: 19% Quarterstaff, 16% Crossbow filler)
56-60% increased Effect of Suffixes
```

The Adorned amplifica sus efectos en **73%** (son Rare+Corrupted). Eso convierte, por ejemplo, el 35% Crit Damage en un efectivo ~60.5% por joya, y el 28% Crit Hit Chance en ~48% por joya. Multiplicado por 12 joyas = los números del Critical son gigantescos.

**Breakdown individual** (las 12 joyas con nombres, confirmadas):
1. Armageddon Vessel — +5 Str, 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 18% Dmg, 56% Suffix Effect
2. Behemoth Cut — +8% Fire Res, 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 18% Dmg, 56% Suffix Effect
3. Bramble Splinter — 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 18% Dmg (Quarterstaves), 9% Poison Dur, 59% Suffix Effect
4. Foe Heart — +6% Cold Res, 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 18% Attack Dmg, 59% Suffix Effect
5. Foe Hope — 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 16% Dmg, 3% AtkSpd Crossbows, 58% Suffix Effect
6. Glyph Pause — 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 18% Attack Dmg, 56% Suffix Effect
7. Glyph Spark — +5 Str, 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 16% Attack Dmg, 59% Suffix Effect
8. Loath Shine — 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 18% Attack Dmg, 59% Suffix Effect
9. Maelström Cut — 28% Crit Hit, 36% Crit Dmg, 7% AtkSpd, 16% Attack Dmg, 60% Suffix Effect
10. Oblivion Desire — 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 19% Dmg (Quarterstaves), 57% Suffix Effect
11. Rapture Heart — 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 19% Dmg (Quarterstaves), 15% Dmg Crossbows, 56% Suffix Effect
12. Viper Eye — 28% Crit Hit, 35% Crit Dmg, 7% AtkSpd, 18% Attack Dmg, 56% Suffix Effect

---

## 8. Notables del Árbol Pasivo (Confirmados)

**The Seven Pillars** *(Qimah — conditional)*
```
Estado positivo:
  +5% to all Elemental Resistances
  3% increased Movement Speed
  15% increased Global Armour, Evasion and Energy Shield
  20% increased Presence Area of Effect
  12% increased Cooldown Recovery Rate
  +5 to all Attributes
  5% increased Experience gain

Estado negativo:
  -5% to all Elemental Resistances
  3% reduced Movement Speed
  15% reduced Global Armour, Evasion and Energy Shield
  (etc.)
```

**Tribal Medicine** *(Eye of Hinekora)*
```
30% increased Global Armour, Evasion and Energy Shield
+15% of Armour also applies to Elemental Damage
Gain Deflection Rating equal to 12% of Evasion Rating
12% faster start of Energy Shield Recharge
```

**Valley of the Titans** *(Medallion)*
```
30% increased Charm Charges gained
+1 Charm Slot
30% increased Charm Effect Duration
+1 Charm Slot
```
*Este notable da +1 Charm Slot dos veces = +2 Charm Slots totales. Con los 2 del Mageblood = hasta 4 charm slots (límite del juego = 3).*

**Quest Rewards en árbol**: Ngamahu's Test, Tasalio's Test, Tawhoa's Test (básicos de atributos), Goddess of Justice, Venom Draught.

---

## 9. Synergia del Daño — Por Qué Son 28M

Cada multiplicador es **multiplicativo** con el resto:

| Fuente | Multiplicador |
|--------|---------------|
| Arma base: 1.206 DPS | Base |
| +5 Level Melee Skills (arma) + +4 Level Melee (amulet) + +2 Motoric Implants = **+11 efectivos niveles** | ~2.5× scaling |
| Flicker Strike Level 21 (+Prism of Belief +3) = Level 24 efectivo | Damage scaling |
| 352% Attack Damage base (Flicker Strike) | × |
| 12× Emerald Jewels: ~48% Crit Hit Chance × 73% The Adorned | Crit enorme |
| 12× Emerald Jewels: ~60% Crit Damage × 73% The Adorned | Multip. Crit |
| Pain Attunement: 30% MORE Crit Damage en Low Life | × 1.30 |
| Direstrike II: 70% increased Attack Damage en Low Life | Adicional |
| Olroth's Hubris: Cold + Physical igual al 15% del Runic Ward × 2 | Adds a cada hit |
| Mageblood × 2 Diamond Legacy (50% increased effect) | Crit Hit Chance masivo |
| Trinity: 7% more Elemental Damage × 30 Affinity acumulada | Hasta × 1.5+ |
| Kalandra's Touch: duplica todos los elemental adds del Breach Ring | × 2 en adds |
| Quality × 33% total → Advanced Thaumaturgy → 33% more Crit Hit Chance | × |
| Twice Corrupted en Flicker Strike: +1 Level + Quality adicional | Extra scaling |

La clave es que **todos los multiplicadores se apilas sobre una base ya enorme** (arma 1.206 DPS base × +11 niveles efectivos × 352% Atk Damage × crit casi garantizada × Pain Attunement × Trinity × Herald procs).

---

## 10. Mageblood — ¿Puedes Permitírtelo?

Según la sesión anterior, crees que sí. Prioridad de inversión recomendada para el build:

1. **Golem Chant con +5 Melee** — fundamental, sin esto el daño colapsa
2. **The Adorned + Voices + 12 Emerald Corrupted** — el núcleo del scaling de joyas
3. **Prism of Belief** (+3 Flicker levels) — relativamente asequible, impacto enorme
4. **Mageblood** — caro pero reemplaza gestión de flasks Y da movespeed explosivo
5. **Kalandra's Touch** — el doble de los adds del Breach Ring es un salto de DPS significativo
6. **Torment Torc con Eternal Rage** — necesario para el mecanismo de Low Life
7. **Twice Corrupted gems** — costoso, hacer al final cuando el resto está listo

---

## 11. Resumen Ejecutivo para David

| Pregunta | Respuesta |
|----------|-----------|
| ¿Qué es "Diamond Legacy Flask"? | No existe. Es el Legacy of Diamond del Mageblood (el cinturón). |
| ¿Cómo se queda en Low Life siempre? | Eternal Rage + Atziri's Communion reserva 66% de su vida máxima permanentemente. |
| ¿Por qué Low Life es bueno? | Pain Attunement +30% MORE Crit Damage + Starkonja rune dobla Evasion + Direstrike +70% Attack Damage. |
| ¿Rotación mapping? | Tempest Flurry → combo → Ailith's Chimes → Power Charges → Charged Staff → Flicker Strike en bucle. |
| ¿Rotación boss? | Whirling Assault para gap-close+combo → cargas máximas → Charged Staff a tope → Flicker Strike burst. |
| ¿Por qué Mageblood da movespeed? | Legacy of Quicksilver permanente + Legacy of Jade (Evasion) + 20% Flask Recovery instant. |
| ¿DPS total? | 28.000.000 verificado en poe.ninja con Flicker Strike como skill principal. |

---

*Datos extraídos directamente de poe.ninja (DOM tooltip dump) · Liga Runas de Aldur 0.5/0.5.1 · Junio 2026*
