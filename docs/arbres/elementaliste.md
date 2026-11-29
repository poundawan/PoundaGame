# Arbre de progression — Élémentaliste (v0.1)

> Construit le 2026-11-29 avec le cadre commun [docs/progression.md](../progression.md) (v0.1).
> Sujet de la bible : **s67**. Maquette visuelle : [elementaliste.html](elementaliste.html).
> Collection de la bible : `data/projet/arbres`, documents `elementaliste-*`.

**Rôle** : gros dégâts à distance, fragile (PV 7, Défense 0, Maîtrise 12, Éclats 7, Instinct 10).
Les éléments (feu, givre, foudre, pierre) ne sont qu'une saveur de la classe.

**Sorts de départ (niveau 1)** : Étincelle, Flocon, Décharge, Gravillons. C'est une **exception
au cadre** (3 sorts) : voir les questions ouvertes.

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

| id | Voie | Type | Nom FR / EN | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|
| `lis-a` | A | amél. | **Trait de feu** / Fire bolt | Étincelle devient Trait de feu : d8 au lieu de d6 (portée 6, 1 Éclat). | 1 | racine |
| `lis-b` | B | amél. | **Arc de foudre** / Lightning arc | Décharge rebondit 2 fois au lieu d'une, et chaque rebond peut aller jusqu'à 3 cases de la créature précédente. | 1 | racine |
| `lis-c` | C | passif | **Écho** / Echo | Quand un de tes sorts met une créature à terre, tu regagnes 1 Éclat (1 fois par tour, sans dépasser ton maximum). | 1 | racine |
| `lis-ab` | A–B | explo | **Brûle-ronces** / Bramble burner | Exploration, 1 fois par tuile, 1 action : tu brûles des ronces ou des racines qui bloquent un passage. Rouvre aussi une sortie fermée par l'événement « Racines ». | 1 | lis-a, lis-b |
| `lis-bc` | B–C | explo | **Pont de pierre** / Stone bridge | Exploration, 1 fois par mission, 1 action : tu fais surgir un pont de pierre sur une eau profonde ou un trou (jusqu'à 3 cases), ou tu dégages un éboulement. | 1 | lis-b, lis-c |
| `lis-ca` | C–A | passif | **Peau de givre** / Frost skin | 1 fois par combat, quand tu es touché, sans action : tu subis 3 dégâts de moins. | 1 | lis-c, lis-a |

### Pénombre (niveaux 6–10, 1,5 PP)

| id | Voie | Type | Nom FR / EN | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|
| `pen-a1` | A1 Brasier | sort | **Lance de feu** / Fire lance | Nouveau sort : 2 Éclats, portée 6, une cible, d12. | 1,5 | lis-a, lis-ca |
| `pen-a2` | A2 Précision | passif | **Visée** / Aim | +1 pour toucher avec tes sorts à une seule cible ; +2 à la place si tu ne t'es pas déplacé ce tour. | 1,5 | lis-a, lis-ab |
| `pen-b1` | B1 Chaîne | amél. | **Chaîne d'éclairs** / Chain lightning | Décharge (ou Arc de foudre) : tous ses jets de dégâts passent à d6, et +1 rebond. | 1,5 | lis-b, lis-ab |
| `pen-b2` | B2 Averse | amél. | **Pluie de pierres** / Stone rain | Gravillons devient Pluie de pierres : d6 à chaque créature touchée, zone 2 × 3 à portée 5. | 1,5 | lis-b, lis-bc |
| `pen-c1` | C1 Réserve | passif | **Économe** / Thrifty | 1 fois par tour, un sort qui te coûte 2 Éclats ou plus (Surcharge comprise) coûte 1 Éclat de moins. | 1,5 | lis-c, lis-bc |
| `pen-c2` | C2 Givre | amél. | **Éclat de givre** / Frost shard | Flocon devient Éclat de givre : d6, et la cible a −2 en déplacement à son prochain tour au lieu de −1. | 1,5 | lis-c, lis-ca |

### Profondeurs (niveaux 11–15, 2 PP)

| id | Voie | Type | Nom FR / EN | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|
| `pro-a1` | A1 Brasier | amél. | **Flamme vive** / Living flame | Trait de feu (ou Étincelle) passe à d10, et la cible brûle : elle subit d4 au début de son prochain tour. | 2 | pen-c2, pen-a1, pen-a2 |
| `pro-a2` | A2 Précision | passif | **Point faible** / Weak spot | 1 fois par combat, sans action : ton prochain sort à une seule cible touche automatiquement et ses dégâts sont doublés. | 2 | pen-a1, pen-a2, pen-b1 |
| `pro-b1` | B1 Chaîne | passif | **Conducteur** / Conductor | Les rebonds de Décharge (et de ses améliorations) touchent automatiquement : seule la première cible fait un jet. | 2 | pen-a2, pen-b1, pen-b2 |
| `pro-b2` | B2 Averse | sort | **Éboulement** / Rockslide | Nouveau sort : 2 Éclats, zone 3 × 3 à portée 5, d6 à chaque créature (un jet par créature) ; la zone devient terrain difficile jusqu'à ton prochain tour. | 2 | pen-b1, pen-b2, pen-c1 |
| `pro-c1` | C1 Réserve | explo | **Cœur de lanterne** / Lantern heart | Exploration, 1 fois par mission, 1 action : tu verses jusqu'à 4 Éclats dans la grande lanterne, qui regagne autant de charges. | 2 | pen-b2, pen-c1, pen-c2 |
| `pro-c2` | C2 Givre | amél. | **Gel** / Deep freeze | Éclat de givre (ou Flocon) passe à d8 et immobilise la cible jusqu'à la fin de son prochain tour. Contre un boss : −2 en déplacement seulement. | 2 | pen-c1, pen-c2, pen-a1 |

### Cœur du Voile (niveaux 16–20, 2,5 PP)

| id | Voie | Type | Nom FR / EN | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|
| `coe-a1` | A1 Brasier | amél. | **Fournaise** / Furnace | Lance de feu coûte 1 Éclat au lieu de 2, et la cible brûle : elle subit d6 au début de son prochain tour. | 2,5 | pro-c2, pro-a1, pro-a2 |
| `coe-a2` | A2 Précision | passif | **Coup de grâce** / Finishing blow | 1 fois par tour, quand ton sort à une seule cible met une créature à terre, tu relances aussitôt le même sort sur une autre cible à portée, sans action ni Éclat. | 2,5 | pro-a1, pro-a2, pro-b1 |
| `coe-b1` | B1 Chaîne | amél. | **Orage** / Thunderstorm | Décharge (et ses améliorations) : tous ses jets passent à d8, +2 rebonds, et chaque rebond peut aller jusqu'à 4 cases. | 2,5 | pro-a2, pro-b1, pro-b2 |
| `coe-b2` | B2 Averse | passif | **Avalanche** / Avalanche | Tes sorts de zone touchent automatiquement chaque créature de la zone (plus de jet), et leur zone grandit d'une rangée (2 × 3 → 3 × 3, 3 × 3 → 3 × 4). | 2,5 | pro-b1, pro-b2, pro-c1 |
| `coe-c1` | C1 Réserve | passif | **Débordement** / Overflow | 1 fois par combat, sans action : tu regagnes 3 Éclats (sans dépasser ton maximum). | 2,5 | pro-b2, pro-c1, pro-c2 |
| `coe-c2` | C2 Givre | sort | **Armure de givre** / Frost armor | Nouveau sort : 1 Éclat, toi ou un allié à 4 cases, +2 Défense tout le combat (une seule active à la fois). La 1re créature qui le touche au contact a −2 en déplacement à son prochain tour. | 2,5 | pro-c1, pro-c2, pro-a1 |

### Pouvoirs (dès le niveau 18, 5 PP, 1 fois par combat, un seul par héros)

Accès : niveau 18 et au moins 5 nœuds dans la branche (passerelles comprises, racine non),
plus l'un des deux nœuds de la branche au Cœur du Voile.

| id | Branche | Nom FR / EN | Effet | PP | Prérequis |
|---|---|---|---|---|---|
| `pou-a` | A Puissance | **Nova** / Nova | 1 action : une cible à 8 cases subit 3d12, sans jet pour toucher. | 5 | coe-a1, coe-a2 |
| `pou-b` | B Étendue | **Tempête élémentaire** / Elemental storm | 1 action : toutes les créatures à 2 cases d'un point à portée 6 subissent d8, sans jet, et ont −2 en déplacement à leur prochain tour. | 5 | coe-b1, coe-b2 |
| `pou-c` | C Flux | **Avatar** / Avatar | Sans action : pendant ce tour et le suivant, chacun de tes sorts reçoit la Surcharge sans payer d'Éclat de plus, et tu as +2 Défense. | 5 | coe-c1, coe-c2 |

### Effets en anglais (nœuds)

| id | Effect |
|---|---|
| `lis-a` | Spark becomes Fire bolt: d8 instead of d6 (range 6, 1 Shard). |
| `lis-b` | Static jolt bounces twice instead of once, and each bounce can reach up to 3 squares from the previous creature. |
| `lis-c` | When one of your spells takes a creature down, you regain 1 Shard (once per turn, up to your maximum). |
| `lis-ab` | Exploration, once per tile, 1 action: you burn brambles or roots blocking a passage. Also reopens an exit closed by the “Roots” event. |
| `lis-bc` | Exploration, once per mission, 1 action: you raise a stone bridge over deep water or a hole (up to 3 squares), or clear a rockfall. |
| `lis-ca` | Once per fight, when you are hit, without an action: you take 3 less damage. |
| `pen-a1` | New spell: 2 Shards, range 6, one target, d12. |
| `pen-a2` | +1 to hit with your single-target spells; +2 instead if you have not moved this turn. |
| `pen-b1` | Static jolt (or Lightning arc): all its damage rolls become d6, and +1 bounce. |
| `pen-b2` | Pebble shower becomes Stone rain: d6 to each creature hit, 2 × 3 area within range 5. |
| `pen-c1` | Once per turn, a spell that costs you 2 Shards or more (Overcharge included) costs 1 Shard less. |
| `pen-c2` | Snowflake becomes Frost shard: d6, and the target gets −2 movement on its next turn instead of −1. |
| `pro-a1` | Fire bolt (or Spark) becomes d10, and the target burns: it takes d4 at the start of its next turn. |
| `pro-a2` | Once per fight, without an action: your next single-target spell hits automatically and its damage is doubled. |
| `pro-b1` | Static jolt’s bounces (and its upgrades’) hit automatically: only the first target is rolled. |
| `pro-b2` | New spell: 2 Shards, 3 × 3 area within range 5, d6 to each creature (one roll per creature); the area becomes difficult terrain until your next turn. |
| `pro-c1` | Exploration, once per mission, 1 action: you pour up to 4 Shards into the great lantern, which regains as many charges. |
| `pro-c2` | Frost shard (or Snowflake) becomes d8 and roots the target until the end of its next turn. Against a boss: only −2 movement. |
| `coe-a1` | Fire lance costs 1 Shard instead of 2, and the target burns: it takes d6 at the start of its next turn. |
| `coe-a2` | Once per turn, when your single-target spell takes a creature down, you immediately recast the same spell on another target in range, with no action or Shard. |
| `coe-b1` | Static jolt (and its upgrades): all its rolls become d8, +2 bounces, and each bounce can reach up to 4 squares. |
| `coe-b2` | Your area spells automatically hit every creature in the area (no roll), and their area grows by one row (2 × 3 → 3 × 3, 3 × 3 → 3 × 4). |
| `coe-c1` | Once per fight, without an action: you regain 3 Shards (up to your maximum). |
| `coe-c2` | New spell: 1 Shard, you or an ally within 4 squares, +2 Defense for the whole fight (only one active at a time). The first creature that hits them in melee gets −2 movement on its next turn. |
| `pou-a` | Power, once per fight, 1 action: one target within 8 squares takes 3d12, no attack roll. |
| `pou-b` | Power, once per fight, 1 action: every creature within 2 squares of a point within range 6 takes d8, no roll, and gets −2 movement on its next turn. |
| `pou-c` | Power, once per fight, without an action: this turn and the next, each of your spells gets Overcharge without paying the extra Shard, and you have +2 Defense. |

### Aptitudes d'exploration par branche

- **Puissance** : Brûle-ronces (passerelle A–B).
- **Étendue** : Brûle-ronces (A–B), Pont de pierre (B–C).
- **Flux** : Pont de pierre (B–C), Cœur de lanterne (C1).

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
| Lance de feu | Sort de plus (1) ; d12 contre d8, moins le 2e Éclat : 0,5. |
| Visée | +1 pour toucher (1) + bonus si l'on reste sur place (0,5). |
| Chaîne d'éclairs, Pluie de pierres, Éclat de givre | 1 cran (1) + 1 cible, 1 rangée ou −1 déplacement (0,5). |
| Économe | −1 Éclat sur un sort à 2 (1), qui marche aussi avec la Surcharge (0,5). |
| Flamme vive | 1 cran (1) + un dé de brûlure (1). |
| Point faible | Touche sûre + dégâts doublés, 1 fois par combat : environ 2. |
| Conducteur | Les rebonds (2 à 4) ne ratent plus : environ +40 % de dégâts sur les rebonds, 2. |
| Éboulement | Sort de plus (1) + zone 3 × 3 (0,5) + terrain difficile (0,5), compensé par le coût de 2 Éclats. |
| Cœur de lanterne | Jusqu'à 4 charges de lanterne par mission : 2. |
| Gel | 1 cran (1) + immobilisation (1). |
| Fournaise | −1 Éclat (1) + brûlure d6 (1,5). |
| Coup de grâce | Une action et un sort gratuits quand on achève une cible, 1 fois par tour : 2,5. |
| Orage | 1 cran (1) + 2 rebonds (1) + portée des rebonds (0,5). |
| Avalanche | Les zones ne ratent plus (2) + 1 rangée (0,5). |
| Débordement | 3 Éclats par combat : 2,5. |
| Armure de givre | Un sort de soutien de niveau 1 (+2 Défense, 1) + ralentissement (0,5) + cible au choix, dont un allié (1). |
| Nova | 3d12 sans jet ≈ 19,5 dégâts, 1 fois par combat : 5. |
| Tempête élémentaire | d8 sans jet sur une zone 5 × 5 + ralentissement : 5 contre un groupe. |
| Avatar | 2 tours de Surcharge gratuite (environ 4 Éclats et +4 dégâts) + 2 tours à +2 Défense : 5. |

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
3. **Nombre de sorts au niveau 20** : 4 sorts de départ + 3 nouveaux sorts au plus (Lance de feu,
   Éboulement, Armure de givre). Un héros en prend en général 1 ou 2, soit 5 à 7 cartes de sort.
   C'est un peu sous les « 8 à 10 » du cadre, mais beaucoup de nœuds améliorent des sorts.
   À voir s'il faut un 4e nouveau sort.
4. **Écho** (Lisière) peut valoir plus de 1 PP contre des groupes de Chenilles : à surveiller en
   simulation. Correction possible : 1 fois par combat au lieu de 1 fois par tour.
5. **Surcharge et d12** : Lance de feu (d12) ne peut pas être surchargée, ce qui rend Avatar
   moins utile pour Brasier. À voir s'il faut un cran « d12 + 2 » au-delà de d12.
6. **Améliorations en chaîne** : chaque amélioration remplace la carte du sort, quelle que soit la
   version déjà prise. Par exemple, Flamme vive peut se prendre sans Trait de feu ; elle donne
   alors directement Étincelle d10 avec la brûlure. À confirmer pour l'appli (une seule carte, la
   plus haute version).
7. **Nova** (3d12 ≈ 19,5) dépasse les PV du Lumivore de la mission 1 (23 PV à 2 héros). Ce sera
   à recaler sur les boss du Cœur du Voile quand ils existeront.
