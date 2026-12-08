# Arbre de progression : le Pisteur (v0.2)

> Construit le 30/11/2026 avec la conversation de classe Pisteur, dans le cadre commun
> [docs/progression.md](../progression.md). v0.2 : coûts en Éclats et pouvoirs payants, selon la
> règle commune ajoutée au cadre (§4, « Coût des sorts en Éclats », branche arbres/elementaliste ;
> synthèse dans docs/arbres/couts-communs.md). Maquette visuelle : [pisteur.html](pisteur.html).
> Sujet de la bible : s66. Documents de la bible : collection `data/projet/arbres`, ids `pisteur-…`.

Rappel de la classe : distance, traits guidés, marques de chasse et pièges. Niveau 1 : PV 9,
Défense 1, Maîtrise 12, Éclats 5, Instinct 11 (plafond 18). Sorts de départ : **Arc de lumière**
(1 Éclat, portée 6, d6), **Cible illuminée** (1 Éclat, portée 6, +1 pour toucher la cible pour
tout le groupe, une cible à la fois) et **Piège runique** (1 Éclat, case à 3, d8 et la créature
ne bouge plus 1 round).


## Jeu à deux : nœud duo (proposition à valider)

> **Jeu à deux (2026-12-08, [duo.md](../duo.md))** : au niveau 1, PV 12, Défense 1, Maîtrise 12, Éclats 5, Instinct 11 (les +3 PV du jeu à deux font partie des PV de base). Vérifier qu'il survit quand les créatures arrivent au contact (duo.md §4).
> Les nœuds de l'arbre ci-dessous ne sont pas encore revus pour le jeu à deux.

Chaque arbre reçoit un **nœud duo** à la Lisière (1 PP), qui marche avec n'importe quelle classe partenaire
et remplace une passerelle ou une aptitude peu utile à deux (duo.md §5). Le nœud remplacé reste à choisir
dans la conversation de la classe.

- **Marque de chasse** — Passif : Cible illuminée lancée sur une créature que son partenaire a touchée ce round ne coûte pas d'Éclat.

## 1. Les branches et la racine

| | Branche FR / EN | Style de jeu | Voies (Pénombre → Cœur) |
|---|---|---|---|
| A | **Œil de l'archer** / Archer's Eye | Tir : dégâts à distance, sur une cible ou sur plusieurs | A1 Précision (un tir fort) · A2 Volée (plusieurs cibles) |
| B | **Voie du chasseur** / Hunter's Path | Chasse : marques, soutien du groupe, pistage en exploration | B1 Marque (Cible illuminée) · B2 Pistage (exploration) |
| C | **Toile de runes** / Rune Web | Pièges : préparer le terrain, contrôler les créatures | C1 Pose (poser plus, plus vite) · C2 Runes (nouveaux pièges) |

Anneau des voies : A1 A2 B1 B2 C1 C2, puis C2 touche A1. Les voies voisines se combinent :
Volée + Marque (tirer sur la proie), Pistage + Pose (préparer le terrain avant le combat),
Runes + Précision (pièges lancés de loin).

**Racine — Premier trait / First Shot** (niveau 2, 1 PP) : au début de chaque combat, avant le
premier round, le Pisteur tire un Arc de lumière gratuit (sans action ni Éclat). Il a vu la proie
avant tout le monde. Ce talent sert aux trois branches.

## 2. Les 28 nœuds

Colonne 💎 : coût en Éclats du sort donné ou modifié par le nœud, et des pouvoirs (règle commune :
nouveau sort au plus 2 en Lisière, 3 en Pénombre, 4 en Profondeurs, 5 au Cœur ; une amélioration
coûte au plus 1 Éclat de plus que la version d'avant ; pouvoirs payants, environ les deux tiers de la
réserve au niveau 18, soit 5 pour le Pisteur). « — » : le nœud ne touche à aucun sort.

Types : nouveau sort, amélioration (elle remplace la carte de base ; plusieurs améliorations du même
sort se cumulent sur la même carte), passif, exploration, pouvoir. Accès lu ainsi (voir question
ouverte 1) : un nœud de Pénombre s'ouvre avec le nœud de Lisière de sa branche ou la passerelle
voisine ; au-dessus, avec un nœud du palier d'avant dans sa voie ou dans l'une des deux voies voisines.

Aptitudes d'exploration par branche : A → Œil de chasse (passerelle A–B) ; B → Œil de chasse,
Collets d'avance, Lecture des traces, Traque dans la brume, Guide du Voile ; C → Collets d'avance
(passerelle B–C). Chaque branche en a donc au moins une, comme le demande le cadre.

### Racine

| id | Voie | Type | Nom FR / EN | Effet | 💎 | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| `pisteur-racine` | — | Talent de classe | **Premier trait** / First Shot | Au début de chaque combat, avant le premier round, le Pisteur tire un Arc de lumière gratuit (sans action ni Éclat).<br>*EN : At the start of each fight, before the first round, the Tracker fires a free Bow of light (no action, no Shard).* | — | 1 | — |

### Lisière

| id | Voie | Type | Nom FR / EN | Effet | 💎 | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| `pisteur-lis-a` | A (branche) | Amélioration | **Arc tendu** / Drawn Bow | Amélioration d'Arc de lumière : d6 → d8.<br>*EN : Bow of light upgrade: d6 → d8.* | 1 | 1 | Premier trait |
| `pisteur-lis-ab` | passerelle A–B | Exploration | **Œil de chasse** / Hunter's Eye | +2 aux tests d'Instinct pour repérer les créatures cachées et les embuscades. Quand une embuscade survient, le groupe n'est pas surpris.<br>*EN : +2 to Instinct tests to spot hidden creatures and ambushes. When an ambush happens, the group is not surprised.* | — | 1 | Arc tendu ou Lumière de traque |
| `pisteur-lis-b` | B (branche) | Amélioration | **Lumière de traque** / Tracking Light | Amélioration de Cible illuminée : tout le groupe a +2 (au lieu de +1) pour toucher la cible.<br>*EN : Spotlight upgrade: the whole group gets +2 (instead of +1) to hit the target.* | 1 | 1 | Premier trait |
| `pisteur-lis-bc` | passerelle B–C | Exploration | **Collets d'avance** / Snares Ahead | En exploration, le Pisteur pose 1 Piège runique gratuit (sans Éclat) sur la tuile. Il est déjà en place si un combat commence sur cette tuile.<br>*EN : While exploring, the Tracker sets 1 free Rune trap (no Shard) on the tile. It is already in place if a fight starts on that tile.* | — | 1 | Lumière de traque ou Piège tenace |
| `pisteur-lis-c` | C (branche) | Amélioration | **Piège tenace** / Tenacious Trap | Amélioration de Piège runique : la créature prise ne peut plus bouger pendant 2 rounds (au lieu de 1).<br>*EN : Rune trap upgrade: the caught creature cannot move for 2 rounds (instead of 1).* | 1 | 1 | Premier trait |
| `pisteur-lis-ca` | passerelle C–A | Amélioration | **Piège lointain** / Far Trap | Amélioration de Piège runique : portée 3 → 6 cases.<br>*EN : Rune trap upgrade: range 3 → 6 squares.* | 1 | 1 | Piège tenace ou Arc tendu |

### Pénombre

| id | Voie | Type | Nom FR / EN | Effet | 💎 | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| `pisteur-pen-a1` | A1 Précision | Amélioration | **Arc long** / Longbow | Amélioration d'Arc de lumière : +1 cran de dé et portée 6 → 8.<br>*EN : Bow of light upgrade: +1 die step and range 6 → 8.* | 1 | 1,5 | Arc tendu ou Piège lointain |
| `pisteur-pen-a2` | A2 Volée | Nouveau sort | **Tir perçant** / Piercing Shot | Nouveau sort (2 Éclats, ligne de 6) : d8 à chaque créature sur la ligne, un jet par cible.<br>*EN : New spell (2 Shards, 6-square line): d8 to each creature on the line, one roll per target.* | 2 | 1,5 | Arc tendu ou Œil de chasse |
| `pisteur-pen-b1` | B1 Marque | Passif | **Marque mouvante** / Shifting Mark | Quand la cible illuminée tombe, la lumière passe aussitôt sur une autre créature à 6 cases du Pisteur, sans action ni Éclat.<br>*EN : When the lit target falls, the light jumps at once to another creature within 6 squares of the Tracker, no action, no Shard.* | — | 1,5 | Lumière de traque ou Œil de chasse |
| `pisteur-pen-b2` | B2 Pistage | Exploration | **Lecture des traces** / Reading Tracks | En arrivant sur une tuile, l'appli dit au Pisteur combien de créatures l'attendent et leur rang (normale, élite, boss). +2 aux tests pour trouver les passages secrets.<br>*EN : On entering a tile, the app tells the Tracker how many creatures wait there and their rank (normal, elite, boss). +2 to tests to find secret passages.* | — | 1,5 | Lumière de traque ou Collets d'avance |
| `pisteur-pen-c1` | C1 Pose | Amélioration | **Pose double** / Double Set | Amélioration de Piège runique : pose 2 pièges pour le même coût, sur deux cases à portée.<br>*EN : Rune trap upgrade: sets 2 traps for the same cost, on two squares within range.* | 1 | 1,5 | Piège tenace ou Collets d'avance |
| `pisteur-pen-c2` | C2 Runes | Nouveau sort | **Rune d'éclat** / Burst Rune | Nouveau piège (1 Éclat, case à 3) : la créature qui entre la fait exploser, d6 à elle et à toutes les créatures adjacentes.<br>*EN : New trap (1 Shard, square within 3): the creature that enters sets it off, d6 to it and to every adjacent creature.* | 1 | 1,5 | Piège tenace ou Piège lointain |

### Profondeurs

| id | Voie | Type | Nom FR / EN | Effet | 💎 | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| `pisteur-pro-a1` | A1 Précision | Nouveau sort | **Trait d'aube** / Dawn Bolt | Nouveau sort (2 Éclats, portée 8) : d12, et la Défense de la cible compte 2 de moins pour ce tir.<br>*EN : New spell (2 Shards, range 8): d12, and the target's Defense counts as 2 lower for this shot.* | 2 | 2 | Arc long ou Rune d'éclat ou Tir perçant |
| `pisteur-pro-a2` | A2 Volée | Nouveau sort | **Pluie de traits** / Arrow Rain | Nouveau sort (2 Éclats, portée 6) : zone de 2 × 2 cases, d6 à chaque créature, un jet par cible.<br>*EN : New spell (2 Shards, range 6): 2 × 2 area, d6 to each creature, one roll per target.* | 2 | 2 | Tir perçant ou Arc long ou Marque mouvante |
| `pisteur-pro-b1` | B1 Marque | Passif | **Meute** / Pack | Les familiers des héros (celui du Pisteur compris) ont +2 pour toucher et font +1 dégât contre la cible illuminée.<br>*EN : The heroes' familiars (the Tracker's included) get +2 to hit and deal +1 damage against the lit target.* | — | 2 | Marque mouvante ou Tir perçant ou Lecture des traces |
| `pisteur-pro-b2` | B2 Pistage | Exploration | **Traque dans la brume** / Mist Stalking | Hors de la lumière, le Pisteur ne perd du Souffle qu'un tour sur deux. +2 aux tests pour trouver les trésors cachés.<br>*EN : Outside the light, the Tracker only loses Breath every other turn. +2 to tests to find hidden treasures.* | — | 2 | Lecture des traces ou Marque mouvante ou Pose double |
| `pisteur-pro-c1` | C1 Pose | Passif | **Terrain préparé** / Prepared Ground | Au début de chaque combat, avant le premier round, le Pisteur pose 2 Pièges runiques gratuits (sans action ni Éclat).<br>*EN : At the start of each fight, before the first round, the Tracker sets 2 free Rune traps (no action, no Shard).* | — | 2 | Pose double ou Lecture des traces ou Rune d'éclat |
| `pisteur-pro-c2` | C2 Runes | Nouveau sort | **Rune d'aveuglement** / Blinding Rune | Nouveau piège (1 Éclat, case à 3) : la créature qui entre a −3 à ses attaques pendant 2 rounds, et devient la cible illuminée si le Pisteur n'en a pas.<br>*EN : New trap (1 Shard, square within 3): the creature that enters gets −3 to its attacks for 2 rounds, and becomes the lit target if the Tracker has none.* | 1 | 2 | Rune d'éclat ou Pose double ou Arc long |

### Cœur du Voile

| id | Voie | Type | Nom FR / EN | Effet | 💎 | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| `pisteur-coe-a1` | A1 Précision | Amélioration | **Trait de midi** / Noon Bolt | Amélioration de Trait d'aube : 1 Éclat au lieu de 2, +d4 de dégâts et portée 8 → 10.<br>*EN : Dawn Bolt upgrade: 1 Shard instead of 2, +d4 damage and range 8 → 10.* | 1 | 2,5 | Trait d'aube ou Rune d'aveuglement ou Pluie de traits ; il faut connaître Trait d'aube |
| `pisteur-coe-a2` | A2 Volée | Amélioration | **Tempête de traits** / Arrow Storm | Amélioration de Pluie de traits : zone de 3 × 3 cases et d8 à chaque créature.<br>*EN : Arrow Rain upgrade: 3 × 3 area and d8 to each creature.* | 2 | 2,5 | Pluie de traits ou Trait d'aube ou Meute ; il faut connaître Pluie de traits |
| `pisteur-coe-b1` | B1 Marque | Amélioration | **Double marque** / Double Mark | Amélioration de Cible illuminée : 2 cibles illuminées à la fois.<br>*EN : Spotlight upgrade: 2 lit targets at the same time.* | 1 | 2,5 | Meute ou Pluie de traits ou Traque dans la brume |
| `pisteur-coe-b2` | B2 Pistage | Exploration | **Guide du Voile** / Veil Guide | 2 fois par mission, changer de tuile ne coûte aucune charge, même dans la brume. Tout le groupe a +1 aux tests d'Instinct.<br>*EN : Twice per mission, moving to another tile costs no charge, even in the mist. The whole group gets +1 to Instinct tests.* | — | 2,5 | Traque dans la brume ou Meute ou Terrain préparé |
| `pisteur-coe-c1` | C1 Pose | Passif | **Pose éclair** / Swift Set | 1 fois par round, le Pisteur lance Piège runique sans action (il paie l'Éclat).<br>*EN : Once per round, the Tracker casts Rune trap without an action (still paying the Shard).* | — | 2,5 | Terrain préparé ou Traque dans la brume ou Rune d'aveuglement |
| `pisteur-coe-c2` | C2 Runes | Nouveau sort | **Cage de lumière** / Light Cage | Nouveau sort (2 Éclats, portée 6) : la créature ne peut ni bouger ni attaquer pendant 1 round. Un boss peut attaquer, mais ne bouge pas.<br>*EN : New spell (2 Shards, range 6): the creature can neither move nor attack for 1 round. A boss can still attack, but does not move.* | 2 | 2,5 | Rune d'aveuglement ou Terrain préparé ou Trait d'aube |

### Pouvoirs

| id | Voie | Type | Nom FR / EN | Effet | 💎 | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| `pisteur-pou-a` | A (branche) | Pouvoir | **Pluie d'étoiles** / Starfall | Pouvoir, 1 fois par combat, 5 Éclats, 1 action : chaque créature à 8 cases ou moins du Pisteur subit 2d8 (un jet par cible). Niveau 18 et au moins 5 nœuds de la branche Œil de l'archer.<br>*EN : Power, once per fight, 5 Shards, 1 action: every creature within 8 squares of the Tracker takes 2d8 (one roll per target). Level 18 and at least 5 nodes of the Archer's Eye branch.* | 5 | 5 | Trait de midi ou Tempête de traits ; niveau 18 et 5 nœuds de la branche |
| `pisteur-pou-b` | B (branche) | Pouvoir | **Hallali** / Tally-Ho | Pouvoir, 1 fois par combat, 5 Éclats, sans action : pendant 2 rounds (ce round et le suivant), chaque héros gagne 1 action de plus par round, à utiliser seulement contre une cible illuminée. Niveau 18 et au moins 5 nœuds de la branche Voie du chasseur.<br>*EN : Power, once per fight, 5 Shards, no action: for 2 rounds (this round and the next), each hero gains 1 extra action per round, usable only against a lit target. Level 18 and at least 5 nodes of the Hunter's Path branch.* | 5 | 5 | Double marque ou Guide du Voile ; niveau 18 et 5 nœuds de la branche |
| `pisteur-pou-c` | C (branche) | Pouvoir | **Sceau du Voile** / Veil Seal | Pouvoir, 1 fois par combat, 5 Éclats, 1 action, portée 6 : zone de 3 × 3 cases, chaque créature dedans subit 2d8 et ne peut plus bouger pendant 2 rounds (un boss : 1 round). Niveau 18 et au moins 5 nœuds de la branche Toile de runes.<br>*EN : Power, once per fight, 5 Shards, 1 action, range 6: 3 × 3 area, every creature inside takes 2d8 and cannot move for 2 rounds (a boss: 1 round). Level 18 and at least 5 nodes of the Rune Web branch.* | 5 | 5 | Pose éclair ou Cage de lumière ; niveau 18 et 5 nœuds de la branche |

## 3. Budget de la classe

| Palier | Nœuds | Somme PP | PP par nœud | Cible | Écart |
|---|---|---|---|---|---|
| Racine | 1 | 1 | 1 | 1 | 0 % |
| Lisière | 6 | 6 | 1 | 1 | 0 % |
| Pénombre | 6 | 9 | 1,5 | 1,5 | 0 % |
| Profondeurs | 6 | 12 | 2 | 2 | 0 % |
| Cœur du Voile | 6 | 15 | 2,5 | 2,5 | 0 % |
| Pouvoirs | 3 | 15 | 5 | 5 | 0 % |
| **Total** | **28** | **58** | | | |

Les budgets sont des estimations faites avec le barème du cadre (§4). Comment ils sont comptés :

- **Crans de dé et portée** : Arc tendu (1 cran), Arc long (1 cran + 2 cases), Trait de midi
  (−1 Éclat, +d4, +2 cases), Tempête de traits (zone 2 × 2 → 3 × 3 et 1 cran).
- **Sorts neufs** : 1 PP pour un sort simple de niveau 1, plus selon les cibles en plus (Tir perçant,
  Rune d'éclat, Pluie de traits) ou le contrôle (Rune d'aveuglement, Cage de lumière).
- **Sorts gratuits** : Premier trait (1 Arc par combat), Collets d'avance (1 piège par tuile),
  Terrain préparé (2 pièges par combat), Pose éclair (1 action de plus par round pour poser).
- **Exploration** : +2 à un type de test, ou un petit effet par mission (barème du cadre).

**Points à surveiller en simulation** :

- les effets de groupe valent plus quand le groupe est grand : Lumière de traque (+2 pour tous),
  Meute (tous les familiers), Hallali (une action de plus pour chaque héros, pendant 2 rounds) ;
- Pluie d'étoiles (2d8) touche presque toute une tuile de 8 × 8 : forte contre les groupes de
  Chenilles ;
- le cumul Premier trait + Terrain préparé + Pose éclair donne beaucoup d'actions gratuites au
  Pisteur Pièges dès le premier round.

## 4. Arbres types pour les simulations

19 points (sans points bonus). Le nombre est le niveau où le nœud est pris. Les deux arbres
respectent les règles d'accès (vérifié par script sur la maquette).

**Spécialisé Tir**

| Niveau | Nœud | Palier | PP |
|---|---|---|---|
| 2 | Premier trait | Racine | 1 |
| 3 | Arc tendu | Lisière | 1 |
| 4 | Piège lointain | Lisière | 1 |
| 5 | Œil de chasse | Lisière | 1 |
| 6 | Arc long | Pénombre | 1,5 |
| 7 | Tir perçant | Pénombre | 1,5 |
| 8 | Marque mouvante | Pénombre | 1,5 |
| 9 | Rune d'éclat | Pénombre | 1,5 |
| 10 | Lumière de traque | Lisière | 1 |
| 11 | Trait d'aube | Profondeurs | 2 |
| 12 | Pluie de traits | Profondeurs | 2 |
| 13 | Meute | Profondeurs | 2 |
| 14 | Rune d'aveuglement | Profondeurs | 2 |
| 15 | Lecture des traces | Pénombre | 1,5 |
| 16 | Trait de midi | Cœur du Voile | 2,5 |
| 17 | Tempête de traits | Cœur du Voile | 2,5 |
| 18 | Pluie d'étoiles | Pouvoirs | 5 |
| 19 | Double marque | Cœur du Voile | 2,5 |
| 20 | Cage de lumière | Cœur du Voile | 2,5 |

PP cumulés : niveau 5 = 4 · niveau 10 = 11 · niveau 15 = 20,5 · niveau 20 = 35,5.

**Mélangé Chasse et Pièges**

| Niveau | Nœud | Palier | PP |
|---|---|---|---|
| 2 | Premier trait | Racine | 1 |
| 3 | Lumière de traque | Lisière | 1 |
| 4 | Piège tenace | Lisière | 1 |
| 5 | Collets d'avance | Lisière | 1 |
| 6 | Marque mouvante | Pénombre | 1,5 |
| 7 | Pose double | Pénombre | 1,5 |
| 8 | Lecture des traces | Pénombre | 1,5 |
| 9 | Rune d'éclat | Pénombre | 1,5 |
| 10 | Piège lointain | Lisière | 1 |
| 11 | Meute | Profondeurs | 2 |
| 12 | Terrain préparé | Profondeurs | 2 |
| 13 | Rune d'aveuglement | Profondeurs | 2 |
| 14 | Traque dans la brume | Profondeurs | 2 |
| 15 | Œil de chasse | Lisière | 1 |
| 16 | Double marque | Cœur du Voile | 2,5 |
| 17 | Pose éclair | Cœur du Voile | 2,5 |
| 18 | Hallali | Pouvoirs | 5 |
| 19 | Cage de lumière | Cœur du Voile | 2,5 |
| 20 | Guide du Voile | Cœur du Voile | 2,5 |

PP cumulés : niveau 5 = 4 · niveau 10 = 11 · niveau 15 = 20 · niveau 20 = 35.

## 5. Questions ouvertes

1. **Règle d'accès au-dessus de la Pénombre** : le cadre dit « un nœud de sa voie ou de la voie
   voisine reliée par un trait ». Je l'ai lue comme **sa voie et les deux voies voisines** de
   l'anneau (A2 s'ouvre avec A1, A2 ou B1). À confirmer pour toutes les classes.
2. **Amélioration d'un sort qu'on ne connaît pas** : Trait de midi et Tempête de traits améliorent
   des sorts appris dans l'arbre. On peut atteindre ces nœuds par une voie voisine sans connaître le
   sort. J'ai ajouté le prérequis « il faut connaître le sort ». Est-ce une règle commune ?
3. **Plusieurs améliorations d'un même sort** : Piège runique peut recevoir Piège tenace, Piège
   lointain et Pose double. Le cadre dit qu'une amélioration remplace la version de base. Je les fais
   se cumuler sur la même carte : à confirmer.
4. **Effets de groupe et barème** : le PP ne dit pas comment compter un bonus qui profite à tout le
   groupe. Faut-il un coefficient selon la taille du groupe ?
5. **Piège runique sans limite** : ni la bible ni jeu/index.html ne limitent le nombre de pièges
   actifs. Si une limite arrive plus tard (par exemple 3), Pose double et Pose éclair changent de
   valeur.
6. ~~Pouvoirs sans Éclat~~ : **tranché** par la règle commune du 30/11/2026. Les pouvoirs coûtent
   5 Éclats pour le Pisteur et sont renforcés : Pluie d'étoiles d8 → 2d8, Hallali « jusqu'à la fin
   du round suivant » → 2 rounds (3 d'abord, ramené à 2, voir question 7), Sceau du Voile d8 → 2d8.
7. ~~Hallali à 3 rounds~~ : **tranché** le 30/11/2026. Le porteur du projet a validé le repli :
   Hallali dure **2 rounds** (ce round et le suivant). Il reste à surveiller en simulation.
