# Arbre de progression : le Rempart (v0.1)

> Construit le 2026-11-30 avec le cadre commun [`docs/progression.md`](../progression.md) (v0.1).
> Maquette interactive : [`rempart.html`](rempart.html) (FR/EN, arbres types surlignables).
> Bible : collection `data/projet/arbres`, ids `rempart-…`, sujet s63.
> Mis à jour le 2026-11-30 avec la **règle commune des coûts en Éclats** (cadre commun, §4,
> « Coût des sorts en Éclats », et `docs/arbres/couts-communs.md`, tous deux sur la branche
> `arbres/elementaliste`) : le coût 💎 de chaque sort, et des pouvoirs payants et renforcés.

Rappels de la classe (niveau 1) : PV 12, Défense 3 (plafond 10), Maîtrise 10, Éclats 4, Instinct 9.

> **Jeu à deux (2026-12-08, [duo.md](../duo.md) §4)** : au niveau 1, le Rempart passe à **24 PV** et
> **Maîtrise 11**, et Coup de bouclier fait **d8**. Riposte reste un sort ; la branche Riposte est gardée.
> Les nœuds de l'arbre ci-dessous ne sont pas encore revus pour le jeu à deux.
Sorts de départ : **Coup de bouclier** (1 Éclat, jet, corps à corps, d6), **Armure de force**
(1 Éclat, auto, soi ou allié adjacent, +2 Défense tout le combat, une seule active),
**Riposte** (1 Éclat, auto, soi : jusqu'à son prochain tour, chaque attaquant au corps à corps subit d4).


## Jeu à deux : nœud duo (proposition à valider)

Chaque arbre reçoit un **nœud duo** à la Lisière (1 PP), qui marche avec n'importe quelle classe partenaire
et remplace une passerelle ou une aptitude peu utile à deux (duo.md §5). Le nœud remplacé reste à choisir
dans la conversation de la classe.

- **Rempart du binôme** — Passif : quand son Armure de force est sur son partenaire, la prochaine attaque réussie du partenaire fait un cran de dé de plus (d6 → d8). Exemple tiré de duo.md §5.

## 1. Branches et racine

| | Branche FR / EN | Style de jeu | Voie 1 | Voie 2 |
|---|---|---|---|---|
| A | **Égide** / Aegis | protéger les alliés | A1 **Bouclier** / Shield : protéger un allié ciblé (Armure de force) | A2 **Sentinelle** / Sentinel : protéger ses voisins, s'interposer |
| B | **Bastion** / Bastion | attirer les coups, encaisser, riposter | B1 **Provocation** / Taunt : contrôler qui est attaqué | B2 **Riposte** / Retaliation : encaisser et rendre |
| C | **Murs** / Walls | barrières sur le terrain | C1 **Mur** / Wall : couper le terrain, bloquer | C2 **Dôme** / Dome : zones qui abritent |

Anneau des voies : A1 A2 B1 B2 C1 C2, puis C2 touche A1. Voisinages entre branches :
Sentinelle–Provocation, Riposte–Mur, Dôme–Bouclier.

**Racine (niveau 2) : Défi / Challenge.** Le sort Défi (« plus tard » dans la bible) devient le talent
unique : tous les Remparts savent provoquer après la mission 1, quand ils ont appris à connaître les
créatures de la brume.

Les dégâts du Rempart montent surtout **par la riposte** (Riposte, Contre-coup, Représailles) :
Coup de bouclier reste un petit dé.

## 2. Les 28 nœuds

Type : **sort** = nouveau sort, **amél.** = amélioration (remplace la version de base),
**passif** = passif de combat, **explo** = aptitude d'exploration.
Prérequis : la règle des voisins du cadre (§2), plus, pour certaines améliorations, le nœud de base
(voir §6, question 1).

### Racine (1 PP)

| id | Type | Nom FR / EN | Effet | PP | Prérequis |
|---|---|---|---|---|---|
| `rempart-racine` | sort | Défi / Challenge | Nouveau sort (1 Éclat, auto) : les créatures à 3 cases doivent l'attaquer à leur prochain tour. | 1 | niveau 2, obligatoire |

### Lisière (niveaux 3 à 5, 1 PP)

| id | Voie | Type | Nom FR / EN | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|
| `rempart-lis-a` | A | passif | Interposition / Interpose | 1 fois par combat, sans action : il prend à sa place une attaque réussie qui vise un allié adjacent (il en subit les dégâts). | 1 | racine |
| `rempart-lis-ab` | passerelle AB | explo | Veilleur / Watchman | 1 fois par mission : un tour de repos du groupe ne coûte pas de charge de lanterne, et la Brume ne peut pas y placer d'événement. | 1 | Interposition ou Riposte d6 |
| `rempart-lis-b` | B | amél. | Riposte d6 / Retaliate d6 | Riposte : chaque attaquant au corps à corps subit d6 au lieu de d4. | 1 | racine |
| `rempart-lis-bc` | passerelle BC | explo | Épaule de force / Force shoulder | +2 aux tests pour forcer une porte, des racines ou un éboulement, y compris pour rouvrir une sortie fermée par la Brume (Racines). | 1 | Riposte d6 ou Mur de force |
| `rempart-lis-c` | C | sort | Mur de force / Force wall | Nouveau sort (2 Éclats, auto, ligne de 3 cases à 3 cases) : mur infranchissable qui bloque la vue, 2 rounds. | 1 | racine |
| `rempart-lis-ca` | passerelle CA | explo | Garde-pièges / Trap warden | 1 fois par mission : il subit à la place d'un allié l'effet d'un piège ou d'un événement de la Brume (par exemple Lueur trompeuse). | 1 | Mur de force ou Interposition |

### Pénombre (niveaux 6 à 10, 1,5 PP)

| id | Voie | Type | Nom FR / EN | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|
| `rempart-pen-a1` | A1 Bouclier | amél. | Armure lointaine / Far armor | Armure de force : portée 3 cases au lieu d'adjacent. 1 fois par round, quand l'allié protégé est attaqué, le Rempart regagne 1 Éclat. | 1,5 | Interposition ou Garde-pièges |
| `rempart-pen-a2` | A2 Sentinelle | amél. | Bond protecteur / Guardian leap | Interposition : marche aussi pour un allié à 2 cases (le Rempart saute à côté de lui), et il subit les dégâts avec −2. | 1,5 | Interposition ou Veilleur ; **et posséder Interposition** |
| `rempart-pen-b1` | B1 Provocation | sort | Appel / Summons | Nouveau sort (1 Éclat, jet, créature à 4 cases, pas un boss) : la créature est tirée jusqu'à une case adjacente au Rempart. | 1,5 | Riposte d6 ou Veilleur |
| `rempart-pen-b2` | B2 Riposte | amél. | Riposte tenace / Lasting retaliation | Riposte : dure jusqu'à la fin du round suivant (2 rounds) au lieu d'un seul. | 1,5 | Riposte d6 ou Épaule de force |
| `rempart-pen-c1` | C1 Mur | amél. | Mur souple / Supple wall | Mur de force : 1 Éclat au lieu de 2, et la ligne de 3 cases peut faire un coude (en L). | 1,5 | Mur de force ou Épaule de force ; **et posséder Mur de force** |
| `rempart-pen-c2` | C2 Dôme | sort | Dôme de force / Force dome | Nouveau sort (2 Éclats, auto) : dôme de 3 × 3 cases centré sur le Rempart, jusqu'à son prochain tour. Les attaques à distance contre les héros dedans ont −4. | 1,5 | Mur de force ou Garde-pièges |

### Profondeurs (niveaux 11 à 15, 2 PP)

Accès : un nœud Pénombre de la même voie ou d'une voie voisine (anneau A1 A2 B1 B2 C1 C2).

| id | Voie | Type | Nom FR / EN | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|
| `rempart-pro-a1` | A1 | amél. | Armure salvatrice / Saving armor | Armure de force : 1 fois par combat, quand l'allié protégé devrait tomber à 0 PV, l'armure se brise à la place : il reste à 1 PV et l'armure disparaît. | 2 | Pénombre C2, A1 ou A2 |
| `rempart-pro-a2` | A2 | passif | Garde rapprochée / Close guard | Les alliés adjacents au Rempart ont +1 Défense. | 2 | Pénombre A1, A2 ou B1 |
| `rempart-pro-b1` | B1 | amél. | Défi écrasant / Crushing challenge | Défi : portée 4 cases ; une créature défiée qui ne peut pas atteindre le Rempart a −2 pour toucher les autres héros. | 2 | Pénombre A2, B1 ou B2 |
| `rempart-pro-b2` | B2 | passif | Contre-coup / Counterblow | Quand une attaque au contact le rate, l'attaquant subit d4 (d6 si Riposte est active). | 2 | Pénombre B1, B2 ou C1 |
| `rempart-pro-c1` | C1 | explo | Pont de force / Force bridge | Son Mur de force peut se poser à plat, en pont, au-dessus de l'eau, d'un trou ou de racines : cases praticables pour tous (2 rounds en combat, toute la tuile en exploration). | 2 | Pénombre B2, C1 ou C2 ; **et posséder Mur de force** |
| `rempart-pro-c2` | C2 | amél. | Dôme rempart / Rampart dome | Dôme de force : les créatures ne peuvent plus entrer dans le dôme (celles qui y sont déjà restent). | 2 | Pénombre C1, C2 ou A1 ; **et posséder Dôme de force** |

### Cœur du Voile (niveaux 16 à 20, 2,5 PP)

| id | Voie | Type | Nom FR / EN | Effet | PP | Prérequis |
|---|---|---|---|---|---|---|
| `rempart-coe-a1` | A1 | amél. | Armure jumelle / Twin armor | Armure de force : deux Armures peuvent être actives en même temps, sur deux cibles différentes (chacune se lance à part). | 2,5 | Profondeurs C2, A1 ou A2 |
| `rempart-coe-a2` | A2 | passif | Mur vivant / Living wall | Une créature qui entre sur une case adjacente au Rempart doit s'y arrêter (elle ne peut plus avancer ce tour-ci), même si elle vole. | 2,5 | Profondeurs A1, A2 ou B1 |
| `rempart-coe-b1` | B1 | amél. | Défi réflexe / Reflex challenge | Défi : 1 fois par round, il peut le lancer sans action (il paie toujours son Éclat). | 2,5 | Profondeurs A2, B1 ou B2 |
| `rempart-coe-b2` | B2 | amél. | Représailles / Reprisal | Riposte : tant qu'elle est active, elle frappe aussi les créatures qui attaquent au contact un allié adjacent au Rempart. | 2,5 | Profondeurs B1, B2 ou C1 |
| `rempart-coe-c1` | C1 | amél. | Mur-prison / Prison wall | Mur de force : il peut le fermer en anneau autour d'une créature (pas un boss). Elle ne peut ni sortir ni attaquer pendant 1 round, et personne ne peut l'attaquer. | 2,5 | Profondeurs B2, C1 ou C2 ; **et posséder Mur de force** |
| `rempart-coe-c2` | C2 | amél. | Dôme mobile / Moving dome | Dôme de force : dure 2 rounds au lieu d'1, et suit le Rempart quand il se déplace. | 2,5 | Profondeurs C1, C2 ou A1 ; **et posséder Dôme de force** |

### Pouvoirs (niveau 18, 5 PP, 1 fois par combat, 💎 4 Éclats, un seul par héros)

Prérequis communs : niveau 18 et au moins 5 nœuds dans la branche (passerelles comprises, racine non).
Depuis la règle commune, chaque pouvoir coûte 4 Éclats (les deux tiers de la réserve du Rempart au
niveau 18, environ 7) et dure plus longtemps pour garder ses 5 PP.

| id | Branche | Nom FR / EN | Effet | Accès par |
|---|---|---|---|---|
| `rempart-pou-a` | Égide | Égide absolue / Absolute aegis | 4 Éclats, sans action : pendant 2 rounds (jusqu'à la fin du round suivant), les alliés à 3 cases ne subissent aucun dégât. Chaque attaque qui les touche fait perdre 1 PV au Rempart à la place. | Armure jumelle ou Mur vivant |
| `rempart-pou-b` | Bastion | Forteresse vivante / Living fortress | 4 Éclats, sans action, pendant 3 rounds : toutes les créatures à 4 cases sont défiées, Riposte est active, et le Rempart ne peut pas tomber sous 1 PV. | Défi réflexe ou Représailles |
| `rempart-pou-c` | Murs | Citadelle / Citadel | 4 Éclats, sans action, pendant 3 rounds : enceinte de force de 5 × 5 cases centrée sur le Rempart. Aucune créature ne peut y entrer, et les attaques à distance venues de l'extérieur ont −4. Les créatures déjà dedans y restent. | Mur-prison ou Dôme mobile |

### Coûts en Éclats (💎, champ `cout` de la bible)

Plafonds de la règle commune : un nouveau sort coûte au plus 2 en Lisière, 3 en Pénombre, 4 en
Profondeurs, 5 au Cœur ; une amélioration coûte au plus 1 Éclat de plus que la version d'avant.
Tous les coûts du Rempart sont sous ces plafonds : aucun effet de sort n'a changé.

| Nœud | 💎 | Nœud | 💎 |
|---|---|---|---|
| Défi (racine) | 1 | Armure salvatrice | 1 |
| Riposte d6 | 1 | Défi écrasant | 1 |
| Mur de force | 2 | Dôme rempart | 2 |
| Armure lointaine | 1 | Armure jumelle | 1 |
| Appel | 1 | Défi réflexe | 1 |
| Riposte tenace | 1 | Représailles | 1 |
| Mur souple | 1 | Mur-prison | 2 (1 avec Mur souple) |
| Dôme de force | 2 | Dôme mobile | 2 |
| Pouvoirs (les 3) | 4 | | |

Les passifs et les aptitudes d'exploration n'ont pas de coût.

### Aptitudes d'exploration par branche

- Égide : Veilleur (AB), Garde-pièges (CA).
- Bastion : Veilleur (AB), Épaule de force (BC).
- Murs : Épaule de force (BC), Garde-pièges (CA), Pont de force (C1).

## 3. Budget

Comment j'ai compté (unités du cadre, §4) :

| Nœud | Calcul |
|---|---|
| Défi | un sort de niveau 1 de plus = 1 |
| Interposition | environ une attaque évitée par combat sur un allié fragile, l'équivalent d'un sort de niveau 1 = 1 |
| Veilleur, Garde-pièges | petit effet 1 fois par mission = 1 |
| Riposte d6 | un cran de dé = 1 |
| Épaule de force | +2 à un type de test = 1 |
| Mur de force | un sort de niveau 1 de plus (2 Éclats, contrôle) = 1 |
| Armure lointaine | +2 cases de portée (0,5) + jusqu'à 1 Éclat rendu par round (1) |
| Bond protecteur | +1 case de portée (0,5) + −2 aux dégâts subis (1) |
| Appel | un sort de niveau 1 de plus (1) + déplacement forcé (0,5) |
| Riposte tenace | environ un lancer de Riposte économisé par combat (1) + couverture continue (0,5) |
| Mur souple | −1 Éclat sur un sort à 2 (1) + coude (0,5) |
| Dôme de force | un sort de niveau 1 de plus (1) + zone 3 × 3 (0,5) |
| Profondeurs | 2 chacun : un héros sauvé par combat ; +1 Défense pour 1 à 2 alliés ; portée + malus imposé ; dégâts passifs ; pont combat + exploration ; refuge |
| Cœur | 2,5 chacun : un 2e soutien long ; zone d'arrêt ; une action par round ; Riposte doublée sur les alliés ; une créature neutralisée 1 round ; durée ×2 + mobilité |

| Palier | Nœuds | Somme | Cible | Écart |
|---|---|---|---|---|
| Racine | 1 | 1 | 1 | 0 % |
| Lisière | 6 | 6 | 6 × 1 = 6 | 0 % |
| Pénombre | 6 | 9 | 6 × 1,5 = 9 | 0 % |
| Profondeurs | 6 | 12 | 6 × 2 = 12 | 0 % |
| Cœur du Voile | 6 | 15 | 6 × 2,5 = 15 | 0 % |
| Pouvoirs | 3 | 15 | 3 × 5 = 15 | 0 % |
| **Total** | **28** | **58** | **58** | |

Ces valeurs sont des **estimations de conception** : les simulations (§8 du cadre) diront si elles tiennent.

## 4. Arbres types (simulations)

Un point par niveau à partir du niveau 2 (#1 = niveau 2, #19 = niveau 20). Les deux arbres ont été
vérifiés par script contre la règle des voisins, les nœuds de base, le niveau d'ouverture des paliers
et les 5 nœuds de branche du pouvoir.

### Spécialisé Égide (19 points, 36 PP)

| Niveau de simulation | Nœuds |
|---|---|
| 1 | aucun (Coup de bouclier, Armure de force, Riposte) |
| 5 | Défi, Interposition, Veilleur, Garde-pièges |
| 10 | + Armure lointaine, Bond protecteur, Dôme de force, Appel, Riposte d6 |
| 15 | + Armure salvatrice, Garde rapprochée, Dôme rempart, Défi écrasant, Contre-coup |
| 20 | + Armure jumelle, Mur vivant, **Égide absolue** (niveau 18), Dôme mobile, Défi réflexe |

Ordre : racine, lis-a, lis-ab, lis-ca, pen-a1, pen-a2, pen-c2, pen-b1, lis-b, pro-a1, pro-a2, pro-c2,
pro-b1, pro-b2, coe-a1, coe-a2, pou-a, coe-c2, coe-b1.

### Mélangé Bastion + Murs (19 points, 36 PP)

| Niveau de simulation | Nœuds |
|---|---|
| 1 | aucun |
| 5 | Défi, Riposte d6, Épaule de force, Mur de force |
| 10 | + Appel, Riposte tenace, Mur souple, Dôme de force, Garde-pièges |
| 15 | + Défi écrasant, Contre-coup, Pont de force, Dôme rempart, Armure salvatrice |
| 20 | + Représailles, Mur-prison, **Forteresse vivante** (niveau 18), Défi réflexe, Armure jumelle |

Ordre : racine, lis-b, lis-bc, lis-c, pen-b1, pen-b2, pen-c1, pen-c2, lis-ca, pro-b1, pro-b2, pro-c1,
pro-c2, pro-a1, coe-b2, coe-c1, pou-b, coe-b1, coe-a1.

## 5. Notes pour l'appli et les simulations

- Riposte tenace correspond au réglage déjà présent dans `jeu/index.html` (`TUNE.riposteLong`).
- Défi n'est pas codé dans la mission 1 : il arrive au niveau 2, avec la racine.
- Armure jumelle assouplit, pour le Rempart seulement, la règle « un seul soutien actif à la fois par lanceur ».
- Mur vivant s'applique aussi aux créatures volantes (Phalène).

## 6. Questions ouvertes

1. **Prérequis « nœud de base »** : certaines améliorations peuvent s'ouvrir par une voie voisine sans
   le sort qu'elles améliorent (par exemple Dôme rempart depuis Armure lointaine). Décision pour le
   Rempart : il faut aussi posséder le nœud de base (Interposition, Mur de force ou Dôme de force).
   Le cadre commun ne le dit pas : à généraliser aux autres classes ?
2. **Budget des aptitudes d'exploration** : comment compter un effet « 1 fois par mission » face à un
   bonus de combat permanent ? Ici, 1 PP chacun, comme le cadre le suggère.
3. **Égide absolue + Forteresse vivante** : un seul pouvoir par héros, mais deux Remparts dans le même
   groupe pourraient les cumuler. À surveiller en simulation.
4. **Coût des pouvoirs (règle commune)** : 4 Éclats sur une réserve d'environ 7 au niveau 18, c'est
   lourd pour une classe qui lance aussi Défi et Armure de force à chaque combat. Les renforts
   (2 et 3 rounds) sont estimés, pas simulés. À regarder en premier dans les simulations du niveau 20.
5. **Écart de 10 % entre classes** : à comparer quand les 6 tableaux de budget seront prêts.
