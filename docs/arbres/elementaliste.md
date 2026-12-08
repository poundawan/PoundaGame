# Arbre de progression — Élémentaliste (v0.1)

> Construit le 2026-11-29 (coûts en Éclats ajoutés le 2026-11-30) avec le cadre commun [docs/progression.md](../progression.md) (v0.1).
> Sujet de la bible : **s67**. Maquette visuelle : [elementaliste.html](elementaliste.html).
> Collection de la bible : `data/projet/arbres`, documents `elementaliste-*`.

**Rôle** : gros dégâts à distance, fragile (PV 7, Défense 0, Maîtrise 12, Éclats 7, Instinct 10).
Les éléments (feu, givre, foudre, pierre) ne sont qu'une saveur de la classe.

**Sorts de départ (niveau 1)** : Étincelle, Flocon, Décharge, Gravillons. C'est une **exception
au cadre** (3 sorts) : voir les questions ouvertes.


## Jeu à deux : nœud duo (proposition à valider)

> **Jeu à deux (2026-12-08, [duo.md](../duo.md))** : au niveau 1, PV 10, Défense 0, Maîtrise 12, Éclats 7, Instinct 10 (les +3 PV du jeu à deux font partie des PV de base). Piste d'autonomie : plus de contrôle défensif (givre, mur de pierre) en échange d'un peu de dégâts (duo.md §4).
> Les nœuds de l'arbre ci-dessous ne sont pas encore revus pour le jeu à deux.

Chaque arbre reçoit un **nœud duo** à la Lisière (1 PP), qui marche avec n'importe quelle classe partenaire
et remplace une passerelle ou une aptitude peu utile à deux (duo.md §5). Le nœud remplacé reste à choisir
dans la conversation de la classe.

- **Convergence** — Passif : un sort sur une créature que son partenaire a touchée ce round coûte 1 Éclat de moins (minimum 1). Exemple tiré de duo.md §5.

## Les branches

| Branche | Nom FR / EN | Style de jeu | Voies |
|---|---|---|---|
| A | **Puissance** / Power | Gros dégâts sur une cible. | A1 **Brasier** / Blaze (feu) · A2 **Précision** / Precision |
| B | **Étendue** / Reach | Plusieurs cibles : rebonds et zones. | B1 **Chaîne** / Chain (foudre) · B2 **Averse** / Downpour (pierre) |
| C | **Flux** / Flow | Jouer avec la réserve d'Éclats (plafond 12) et survivre. | C1 **Réserve** / Reserve · C2 **Givre** / Frost |

Passerelles : A–B, B–C, C–A. Anneau des voies : A1 A2 B1 B2 C1 C2, puis C2 touche A1.

## Racine (niveau 2)

**Surcharge / Overcharge** (talent de classe, 1 PP) : 1 fois par tour, en lançant un sort, tu peux
payer 1 Éclat de plus pour monter son dé d'un cran (d4 → d6 → d8 → d10 → d12). Sur un sort à
plusieurs dés (rebond, zone), tous ses dés montent. Un sort déjà à d12 ne monte plus.

*EN — Once per turn, when casting a spell, you may pay 1 extra Shard to raise its die one step
(d4 → d6 → d8 → d10 → d12). On a spell with several dice (bounce, area), all its dice go up. A d12
spell cannot go higher.*

## Les 28 nœuds

Types : **sort** (nouveau sort), **amél.** (amélioration : elle remplace la version de base),
**passif** (passif de combat), **explo** (aptitude d'exploration), **talent**, **pouvoir**.
Les ids de la bible sont préfixés : `elementaliste-` + id.

Prérequis : « l'un de » la liste (règles d'accès du cadre). Les passerelles s'ouvrent avec l'un des
deux nœuds de branche qu'elles relient. En Profondeurs et au Cœur, un nœud demande, au palier
précédent, un nœud de sa voie ou de l'une des deux voies voisines sur l'anneau.

### Lisière (niveaux 3–5, 1 PP)

| id | Voie | Type | Nom FR / EN | Coût | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| `lis-a` | A | amél. | **Trait de feu** / Fire bolt | 1 💎 | Étincelle devient Trait de feu : d8 au lieu de d6 (portée 6, 1 Éclat). | 1 | racine |
| `lis-ab` | A–B | explo | **Brûle-ronces** / Bramble burner | — | Exploration, 1 fois par tuile, 1 action : tu brûles des ronces ou des racines qui bloquent un passage. Rouvre aussi une sortie fermée par l’événement « Racines ». | 1 | lis-a, lis-b |
| `lis-b` | B | amél. | **Arc de foudre** / Lightning arc | 1 💎 | Décharge rebondit 2 fois au lieu d’une, et chaque rebond peut aller jusqu’à 3 cases de la créature précédente. Coût inchangé : 1 Éclat. | 1 | racine |
| `lis-bc` | B–C | explo | **Pont de pierre** / Stone bridge | — | Exploration, 1 fois par mission, 1 action : tu fais surgir un pont de pierre sur une eau profonde ou un trou (jusqu’à 3 cases), ou tu dégages un éboulement. | 1 | lis-b, lis-c |
| `lis-c` | C | passif | **Écho** / Echo | — | Quand un de tes sorts met une créature à terre, tu regagnes 1 Éclat (1 fois par tour, sans dépasser ton maximum). | 1 | racine |
| `lis-ca` | C–A | passif | **Peau de givre** / Frost skin | — | 1 fois par combat, quand tu es touché, sans action : tu subis 3 dégâts de moins. | 1 | lis-c, lis-a |

### Pénombre (niveaux 6–10, 1,5 PP)

| id | Voie | Type | Nom FR / EN | Coût | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| `pen-a1` | A1 Brasier | sort | **Lance de feu** / Fire lance | 3 💎 | Nouveau sort : 3 Éclats, portée 6, une cible, d12 + d6. | 1,5 | lis-a, lis-ca |
| `pen-a2` | A2 Précision | passif | **Visée** / Aim | — | +1 pour toucher avec tes sorts à une seule cible ; +2 à la place si tu ne t’es pas déplacé ce tour. | 1,5 | lis-a, lis-ab |
| `pen-b1` | B1 Chaîne | amél. | **Chaîne d’éclairs** / Chain lightning | 2 💎 | Décharge (ou Arc de foudre) coûte désormais 2 Éclats : tous ses jets passent à d6, +2 rebonds, et chaque rebond peut aller jusqu’à 4 cases. | 1,5 | lis-b, lis-ab |
| `pen-b2` | B2 Averse | amél. | **Pluie de pierres** / Stone rain | 2 💎 | Gravillons devient Pluie de pierres, 2 Éclats : d6 à chaque créature touchée, zone 3 × 3 à portée 5. | 1,5 | lis-b, lis-bc |
| `pen-c1` | C1 Réserve | passif | **Économe** / Thrifty | — | 1 fois par tour, un sort qui te coûte 2 Éclats ou plus (Surcharge comprise) coûte 1 Éclat de moins. | 1,5 | lis-c, lis-bc |
| `pen-c2` | C2 Givre | amél. | **Éclat de givre** / Frost shard | 1 💎 | Flocon devient Éclat de givre : d6, et la cible a −2 en déplacement à son prochain tour au lieu de −1. Coût inchangé : 1 Éclat. | 1,5 | lis-c, lis-ca |

### Profondeurs (niveaux 11–15, 2 PP)

| id | Voie | Type | Nom FR / EN | Coût | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| `pro-a1` | A1 Brasier | amél. | **Flamme vive** / Living flame | 2 💎 | Trait de feu (ou Étincelle) coûte désormais 2 Éclats : d12, et la cible brûle : elle subit d4 au début de son prochain tour. | 2 | pen-c2, pen-a1, pen-a2 |
| `pro-a2` | A2 Précision | passif | **Point faible** / Weak spot | — | 1 fois par combat, sans action : ton prochain sort à une seule cible touche automatiquement et ses dégâts sont doublés. | 2 | pen-a1, pen-a2, pen-b1 |
| `pro-b1` | B1 Chaîne | passif | **Conducteur** / Conductor | — | Les rebonds de tes sorts de foudre (Décharge, Orage et leurs améliorations) touchent automatiquement : seule la première cible fait un jet. | 2 | pen-a2, pen-b1, pen-b2 |
| `pro-b2` | B2 Averse | sort | **Éboulement** / Rockslide | 4 💎 | Nouveau sort : 4 Éclats, zone 3 × 3 à portée 5, d10 à chaque créature (un jet par créature) ; la zone devient terrain difficile jusqu’à ton prochain tour. | 2 | pen-b1, pen-b2, pen-c1 |
| `pro-c1` | C1 Réserve | explo | **Cœur de lanterne** / Lantern heart | — | Exploration, 1 fois par mission, 1 action : tu verses jusqu’à 4 Éclats dans la grande lanterne, qui regagne autant de charges. | 2 | pen-b2, pen-c1, pen-c2 |
| `pro-c2` | C2 Givre | amél. | **Gel** / Deep freeze | 2 💎 | Éclat de givre (ou Flocon) coûte désormais 2 Éclats : d10, et la cible est immobilisée jusqu’à la fin de son prochain tour. Contre un boss : −2 en déplacement seulement. | 2 | pen-c1, pen-c2, pen-a1 |

### Cœur du Voile (niveaux 16–20, 2,5 PP)

| id | Voie | Type | Nom FR / EN | Coût | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| `coe-a1` | A1 Brasier | amél. | **Fournaise** / Furnace | 2 💎 | Lance de feu coûte 2 Éclats au lieu de 3, et la cible brûle : elle subit d6 au début de son prochain tour. | 2,5 | pro-c2, pro-a1, pro-a2 |
| `coe-a2` | A2 Précision | passif | **Coup de grâce** / Finishing blow | — | 1 fois par tour, quand ton sort à une seule cible met une créature à terre, tu relances aussitôt le même sort sur une autre cible à portée, sans action ni Éclat. | 2,5 | pro-a1, pro-a2, pro-b1 |
| `coe-b1` | B1 Chaîne | sort | **Orage** / Thunderstorm | 5 💎 | Nouveau sort : 5 Éclats, portée 6 : d8 à la cible, puis jusqu’à 5 rebonds de d8 sur des créatures différentes, chacune à 4 cases au plus de la précédente. Décharge reste dans ta main. | 2,5 | pro-a2, pro-b1, pro-b2 |
| `coe-b2` | B2 Averse | passif | **Avalanche** / Avalanche | — | Tes sorts de zone touchent automatiquement chaque créature de la zone (plus de jet), et leur zone grandit d’une rangée (2 × 2 → 2 × 3, 3 × 3 → 3 × 4). | 2,5 | pro-b1, pro-b2, pro-c1 |
| `coe-c1` | C1 Réserve | passif | **Débordement** / Overflow | — | 1 fois par combat, sans action : tu regagnes 3 Éclats (sans dépasser ton maximum). | 2,5 | pro-b2, pro-c1, pro-c2 |
| `coe-c2` | C2 Givre | sort | **Armure de givre** / Frost armor | 2 💎 | Nouveau sort : 2 Éclats, toi et un allié à 4 cases, +2 Défense tout le combat (une seule Armure de givre active à la fois). La 1re créature qui touche l’un de vous au contact a −2 en déplacement à son prochain tour. | 2,5 | pro-c1, pro-c2, pro-a1 |

### Pouvoirs (dès le niveau 18, 5 PP, 1 fois par combat, un seul par héros)

Accès : niveau 18 et au moins 5 nœuds dans la branche (passerelles comprises, racine non),
plus l'un des deux nœuds de la branche au Cœur du Voile.

| id | Branche | Nom FR / EN | Coût | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|
| `pou-a` | A Puissance | **Nova** / Nova | 6 💎 | Pouvoir, 1 fois par combat, 6 Éclats, 1 action : une cible à 8 cases subit 5d12, sans jet pour toucher. | 5 | coe-a1, coe-a2 |
| `pou-b` | B Étendue | **Tempête élémentaire** / Elemental storm | 6 💎 | Pouvoir, 1 fois par combat, 6 Éclats, 1 action : toutes les créatures à 2 cases d’un point à portée 6 subissent 2d8, sans jet, et ont −2 en déplacement à leur prochain tour. | 5 | coe-b1, coe-b2 |
| `pou-c` | C Flux | **Avatar** / Avatar | 6 💎 | Pouvoir, 1 fois par combat, 6 Éclats, sans action : pendant ce tour et les 2 suivants, tes sorts coûtent 1 Éclat de moins (1 au minimum) et reçoivent la Surcharge sans payer d’Éclat de plus ; tu as +2 Défense. | 5 | coe-c1, coe-c2 |

### Effets en anglais (nœuds)

| id | Effect |
|---|---|
| `lis-a` | Spark becomes Fire bolt: d8 instead of d6 (range 6, 1 Shard). |
| `lis-ab` | Exploration, once per tile, 1 action: you burn brambles or roots blocking a passage. Also reopens an exit closed by the “Roots” event. |
| `lis-b` | Static jolt bounces twice instead of once, and each bounce can reach up to 3 squares from the previous creature. Cost unchanged: 1 Shard. |
| `lis-bc` | Exploration, once per mission, 1 action: you raise a stone bridge over deep water or a hole (up to 3 squares), or clear a rockfall. |
| `lis-c` | When one of your spells takes a creature down, you regain 1 Shard (once per turn, up to your maximum). |
| `lis-ca` | Once per fight, when you are hit, without an action: you take 3 less damage. |
| `pen-a1` | New spell: 3 Shards, range 6, one target, d12 + d6. |
| `pen-a2` | +1 to hit with your single-target spells; +2 instead if you have not moved this turn. |
| `pen-b1` | Static jolt (or Lightning arc) now costs 2 Shards: all its rolls become d6, +2 bounces, and each bounce can reach up to 4 squares. |
| `pen-b2` | Pebble shower becomes Stone rain, 2 Shards: d6 to each creature hit, 3 × 3 area within range 5. |
| `pen-c1` | Once per turn, a spell that costs you 2 Shards or more (Overcharge included) costs 1 Shard less. |
| `pen-c2` | Snowflake becomes Frost shard: d6, and the target gets −2 movement on its next turn instead of −1. Cost unchanged: 1 Shard. |
| `pro-a1` | Fire bolt (or Spark) now costs 2 Shards: d12, and the target burns: it takes d4 at the start of its next turn. |
| `pro-a2` | Once per fight, without an action: your next single-target spell hits automatically and its damage is doubled. |
| `pro-b1` | The bounces of your lightning spells (Static jolt, Thunderstorm and their upgrades) hit automatically: only the first target is rolled. |
| `pro-b2` | New spell: 4 Shards, 3 × 3 area within range 5, d10 to each creature (one roll per creature); the area becomes difficult terrain until your next turn. |
| `pro-c1` | Exploration, once per mission, 1 action: you pour up to 4 Shards into the great lantern, which regains as many charges. |
| `pro-c2` | Frost shard (or Snowflake) now costs 2 Shards: d10, and the target is rooted until the end of its next turn. Against a boss: only −2 movement. |
| `coe-a1` | Fire lance costs 2 Shards instead of 3, and the target burns: it takes d6 at the start of its next turn. |
| `coe-a2` | Once per turn, when your single-target spell takes a creature down, you immediately recast the same spell on another target in range, with no action or Shard. |
| `coe-b1` | New spell: 5 Shards, range 6: d8 to the target, then up to 5 bounces of d8 on different creatures, each within 4 squares of the previous one. Static jolt stays in your hand. |
| `coe-b2` | Your area spells automatically hit every creature in the area (no roll), and their area grows by one row (2 × 2 → 2 × 3, 3 × 3 → 3 × 4). |
| `coe-c1` | Once per fight, without an action: you regain 3 Shards (up to your maximum). |
| `coe-c2` | New spell: 2 Shards, you and one ally within 4 squares, +2 Defense for the whole fight (only one Frost armor active at a time). The first creature that hits either of you in melee gets −2 movement on its next turn. |
| `pou-a` | Power, once per fight, 6 Shards, 1 action: one target within 8 squares takes 5d12, no attack roll. |
| `pou-b` | Power, once per fight, 6 Shards, 1 action: every creature within 2 squares of a point within range 6 takes 2d8, no roll, and gets −2 movement on its next turn. |
| `pou-c` | Power, once per fight, 6 Shards, without an action: this turn and the next 2, your spells cost 1 Shard less (minimum 1) and get Overcharge without paying the extra Shard; you have +2 Defense. |

### Aptitudes d'exploration par branche

- **Puissance** : Brûle-ronces (passerelle A–B).
- **Étendue** : Brûle-ronces (A–B), Pont de pierre (B–C).
- **Flux** : Pont de pierre (B–C), Cœur de lanterne (C1).

## Coûts en Éclats

Décidé le 2026-11-30 : les coûts vont de **1 à 6 Éclats** selon la puissance, car la réserve grandit
(7 Éclats au niveau 1, 11 au niveau 20, 12 pour un Astréen ; +1 Éclat à chaque tour de combat).

- **Les améliorations restent bon marché** (1 ou 2 Éclats). Elles remplacent la carte du sort ;
  un coût élevé ferait perdre le petit sort pas cher.
- **Les gros effets sont de nouveaux sorts** (3 à 5 Éclats). Ils s'ajoutent aux sorts de base.
- **Les pouvoirs coûtent 6 Éclats** et restent limités à 1 fois par combat.
- La Surcharge ajoute +1 Éclat ; Économe retire 1 Éclat (1 fois par tour) sur un sort à 2 ou plus.

| Coût | Sorts (version finale de chaque carte) |
|---|---|
| 1 | Étincelle, Trait de feu, Flocon, Éclat de givre, Décharge, Arc de foudre, Gravillons |
| 2 | Flamme vive, Gel, Chaîne d'éclairs, Pluie de pierres, Lance de feu avec Fournaise, Armure de givre |
| 3 | Lance de feu |
| 4 | Éboulement |
| 5 | Orage |
| 6 | Nova, Tempête élémentaire, Avatar (pouvoirs) |

Pour garder le budget, je compte **+1 Éclat ≈ −1 PP** (l'inverse de l'équivalence du cadre) : un
sort qui coûte plus cher a reçu un effet plus fort.

## Tableau de budget

Les PP sont estimés avec les équivalences du cadre (§4). Les simulations devront les confirmer.

| Palier | Nœuds | Somme (PP) | Moyenne / nœud | Cible | Écart |
|---|---|---|---|---|---|
| Racine | 1 | 1 | 1 | 1 | 0 % |
| Lisière | 6 | 6 | 1 | 1 | 0 % |
| Pénombre | 6 | 9 | 1,5 | 1,5 | 0 % |
| Profondeurs | 6 | 12 | 2 | 2 | 0 % |
| Cœur du Voile | 6 | 15 | 2,5 | 2,5 | 0 % |
| Pouvoirs | 3 | 15 | 5 | 5 | 0 % |

Détail des estimations :

| Nœud | Calcul |
|---|---|
| Surcharge | 1 cran de dé, mais il coûte 1 Éclat à chaque fois : 1. |
| Trait de feu | 1 cran (d6 → d8) : 1. |
| Arc de foudre | +1 cible (0,5) + 1 case de rebond (0,5) : 1. |
| Écho | Environ 1 Éclat par combat : 1. **Peut dépasser** contre des groupes de petites créatures. |
| Brûle-ronces, Pont de pierre | Petit effet d'exploration : 1. |
| Peau de givre | −3 dégâts une fois par combat (à peu près un coup de d6 évité) : 1. |
| Lance de feu (3 💎) | Sort de plus (1) + d12 + d6 sur une cible (+2,5), moins 2 Éclats de plus que Trait de feu (−2) : 1,5. |
| Visée | +1 pour toucher (1) + bonus si l'on reste sur place (0,5). |
| Chaîne d'éclairs (2 💎) | 1 cran (1) + 2 rebonds (1) + portée des rebonds (0,5), moins 1 Éclat (−1) : 1,5. |
| Pluie de pierres (2 💎) | 1 cran (1) + zone 2 × 2 → 3 × 3 (1,5), moins 1 Éclat (−1) : 1,5. |
| Éclat de givre (1 💎) | 1 cran (1) + −1 déplacement de plus (0,5) : 1,5. |
| Économe | −1 Éclat sur un sort à 2 (1), qui marche aussi avec la Surcharge (0,5). |
| Flamme vive (2 💎) | 2 crans, d8 → d12 (2) + brûlure d4 (1), moins 1 Éclat (−1) : 2. |
| Point faible | Touche sûre + dégâts doublés, 1 fois par combat : environ 2. |
| Conducteur | Les rebonds (2 à 4) ne ratent plus : environ +40 % de dégâts sur les rebonds, 2. |
| Éboulement (4 💎) | Sort de plus (1) + zone 3 × 3 en d10 (+3,5) + terrain difficile (0,5), moins 3 Éclats de plus que Gravillons (−3) : 2. |
| Cœur de lanterne | Jusqu'à 4 charges de lanterne par mission : 2. |
| Gel (2 💎) | 2 crans, d6 → d10 (2) + immobilisation (1), moins 1 Éclat (−1) : 2. |
| Fournaise | Lance de feu 3 → 2 Éclats (1) + brûlure d6 (1,5). |
| Coup de grâce | Une action et un sort gratuits quand on achève une cible, 1 fois par tour : 2,5. |
| Orage (5 💎) | Nouveau sort qui s'ajoute à Décharge (1) + d8 sur 6 créatures à 4 cases (+5,5), moins 4 Éclats de plus que Décharge (−4) : 2,5. |
| Avalanche | Les zones ne ratent plus (2) + 1 rangée (0,5). |
| Débordement | 3 Éclats par combat : 2,5. |
| Armure de givre (2 💎) | Sort de soutien (+2 Défense tout le combat, 1) sur 2 héros (+1) + ralentissement (0,5) + Défense pour le mage fragile (+1), moins 1 Éclat (−1) : 2,5. |
| Nova (6 💎) | 5d12 sans jet ≈ 32,5 dégâts, 1 fois par combat ; le coût de 6 Éclats est compensé par 2d12 de plus : 5. |
| Tempête élémentaire (6 💎) | 2d8 sans jet sur une zone 5 × 5 + ralentissement : 5 contre un groupe. |
| Avatar (6 💎) | 3 tours : sorts à −1 Éclat et Surcharge gratuite (environ +6 dégâts, 6 à 8 Éclats rendus) et +2 Défense : 5. |

## Deux arbres types (simulations)

L'ordre donne le niveau d'achat (racine au niveau 2, puis 1 point par niveau). Les deux arbres
respectent les règles d'accès : la maquette les vérifie (bouton « Arbre type »).

### Spécialisé : Puissance (pouvoir Nova)

| Niveaux | Nœuds |
|---|---|
| 2 | Surcharge |
| 3–5 | Trait de feu, Peau de givre, Brûle-ronces |
| 6–10 | Lance de feu, Visée, Éclat de givre, Chaîne d'éclairs, Écho (Lisière) |
| 11–15 | Flamme vive, Point faible, Conducteur, Gel, Cœur de lanterne |
| 16–20 | Fournaise, Coup de grâce, **Nova** (18), Armure de givre, Orage |

Ordre (ids) : racine, lis-a, lis-ca, lis-ab, pen-a1, pen-a2, pen-c2, pen-b1, lis-c, pro-a1, pro-a2,
pro-b1, pro-c2, pro-c1, coe-a1, coe-a2, pou-a, coe-c2, coe-b1. Nœuds de Puissance : 9 (passerelles
comprises).

### Mélangé : Étendue et Flux (pouvoir Tempête élémentaire)

| Niveaux | Nœuds |
|---|---|
| 2 | Surcharge |
| 3–5 | Arc de foudre, Écho, Pont de pierre |
| 6–10 | Chaîne d'éclairs, Pluie de pierres, Éclat de givre, Économe, Brûle-ronces (Lisière) |
| 11–15 | Éboulement, Conducteur, Gel, Cœur de lanterne, Visée (Pénombre) |
| 16–20 | Avalanche, Armure de givre, **Tempête élémentaire** (18), Débordement, Coup de grâce |

Ordre (ids) : racine, lis-b, lis-c, lis-bc, pen-b1, pen-b2, pen-c2, pen-c1, lis-ab, pro-b2, pro-b1,
pro-c2, pro-c1, pen-a2, coe-b2, coe-c2, pou-b, coe-c1, coe-a2. Nœuds d'Étendue : 8.

Instantanés pour les simulations (niveaux 1, 5, 10, 15, 20) : prendre les nœuds achetés jusqu'à ce
niveau dans l'ordre ci-dessus (niveau 1 : aucun nœud, 4 sorts de départ).

## Questions ouvertes

1. **4 sorts de départ** : l'Élémentaliste garde Étincelle, Flocon, Décharge et Gravillons, alors que
   le cadre prévoit 3 sorts au niveau 1. Choix assumé. À confirmer dans le cadre commun, ou à
   compenser (par exemple, un sort de départ un peu plus faible).
2. **Accès entre paliers** : je lis « la voie voisine reliée par un trait » comme **les deux voies
   voisines sur l'anneau** (un nœud a donc 3 parents possibles). La maquette suit cette lecture. Si
   le cadre ne voulait qu'une seule voisine, les deux arbres types restent valides, mais quelques
   liens de la maquette disparaissent.
3. **Nombre de sorts au niveau 20** : 4 sorts de départ + 4 nouveaux sorts au plus (Lance de feu,
   Éboulement, Orage, Armure de givre). Les arbres types en prennent 2 ou 3, soit 6 à 7 cartes de
   sort. C'est un peu sous les « 8 à 10 » du cadre.
4. **Écho** (Lisière) peut valoir plus de 1 PP contre des groupes de Chenilles : à surveiller en
   simulation. Correction possible : 1 fois par combat au lieu de 1 fois par tour.
5. **Surcharge et d12** : un dé déjà à d12 ne monte plus. Lance de feu (d12 + d6) ne fait monter que
   son d6, Flamme vive (d12) rien du tout. À voir s'il faut un cran au-delà de d12.
6. **Améliorations en chaîne** : chaque amélioration remplace la carte du sort, quelle que soit la
   version déjà prise. Par exemple, Flamme vive peut se prendre sans Trait de feu ; elle donne
   alors directement Étincelle d10 avec la brûlure. À confirmer pour l'appli (une seule carte, la
   plus haute version).
7. **Nova** (5d12 ≈ 32,5) dépasse largement les PV du Lumivore de la mission 1 (23 PV à 2 héros).
   Ce sera à recaler sur les boss du Cœur du Voile quand ils existeront.
8. **Pouvoirs payants** : réglé le 2026-11-30. La règle de coût est maintenant commune à tous les
   arbres (cadre §4) : pouvoirs à 4–6 Éclats selon la classe, 6 pour l'Élémentaliste. Voir
   [couts-communs.md](couts-communs.md).
9. **Économe** vaut plus qu'avant, car plus de sorts coûtent 2 Éclats ou plus : à surveiller en
   simulation.
