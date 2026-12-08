# Arbre de progression : le Passe-Ombre

> Classe : Passe-Ombre (nom à revoir), sujet s68 de la bible. Mi-distance, maître du placement,
> magie des ombres projetées par la lanterne. Construit selon le cadre commun v0.1
> ([../progression.md](../progression.md)). Maquette : [passeombre.html](passeombre.html).

Valeurs de départ (niveau 1) : PV 9, Défense 2, Maîtrise 11, Éclats 5, Instinct 11.

> **Jeu à deux (2026-12-08, [duo.md](../duo.md) §4)** : PV 12 ; **Pas d'ombre** et **Échange d'ombres**
> remplacent son déplacement et ne coûtent plus d'Éclat (un seul par tour) ; **Lame d'ombre fait d8**.
> Les nœuds de l'arbre ci-dessous ne sont pas encore revus pour le jeu à deux.
Sorts de départ : **Lame d'ombre** (1 Éclat, portée 2, jet, d6), **Pas d'ombre** (1 Éclat,
téléportation à 4 cases à travers tout), **Échange d'ombres** (1 Éclat, portée 4, échange sa place
avec la cible ; auto sur un allié, jet sur une créature). Le 4e sort, **Ombre tirée**, s'apprend en Lisière.

Bible : collection `data/projet/arbres`, un document par nœud (`passeombre-racine`, `passeombre-lis-a`…),
au même schéma que les autres classes (`noeud`, `palier`, `palier_ordre`, `branche`, `voie`, `type`, `pp`,
`cout`, `prerequis`…), plus un champ `arbres_types` qui donne le niveau du nœud dans chaque arbre type.


## Jeu à deux : nœud duo (proposition à valider)

Chaque arbre reçoit un **nœud duo** à la Lisière (1 PP), qui marche avec n'importe quelle classe partenaire
et remplace une passerelle ou une aptitude peu utile à deux (duo.md §5). Le nœud remplacé reste à choisir
dans la conversation de la classe.

- **Ombres jumelles** — Passif : quand il fait un Échange d'ombres avec son partenaire, celui-ci gagne un déplacement gratuit (3 cases) à son prochain tour. Inspiré de l'exemple de duo.md §5, adapté à l'Échange qui remplace désormais le déplacement.

## Règle de l'arbre : les cases d'ombre

Une **case d'ombre** est une case adjacente à un obstacle ou à une créature. L'appli les montre.
Les sorts de départ n'en dépendent pas ; certains nœuds donnent un bonus depuis ou vers l'ombre
(Lame tapie, Gerbe d'ombre, Nuit tranchante, Éclipse).

## Coût des sorts en Éclats (règle commune)

La règle est dans le cadre commun (`docs/progression.md`, §4, « Coût des sorts en Éclats », ajoutée le
2026-11-30 par la conversation de l'Élémentaliste ; synthèse dans `docs/arbres/couts-communs.md`) :
coûts de 1 à 6 Éclats ; un nouveau sort coûte au plus 1 (départ), 2 (Lisière), 3 (Pénombre),
4 (Profondeurs) ou 5 (Cœur du Voile) ; une amélioration coûte au plus 1 Éclat de plus que la version
d'avant ; +1 Éclat de coût vaut environ −1 PP. Les pouvoirs du Passe-Ombre coûtent **5 Éclats**
(les deux tiers de sa réserve de 8 au niveau 18) et sont renforcés d'environ moitié.

La colonne 💎 donne le coût du sort donné ou modifié par le nœud (champ `cout` de la bible). Tous les
sorts du Passe-Ombre restent sous les plafonds : leurs coûts et leurs effets n'ont pas changé. Seuls
les 3 pouvoirs changent :

| Pouvoir | Avant (gratuit) | Après (5 Éclats) |
|---|---|---|
| Mille pas | 3 Lames d'ombre gratuites au plus | **4 au plus** (5 d'abord, ramené à 4 après validation du porteur du projet) |
| Ballet d'ombres | −2 Défense jusqu'à la fin du round | **−2 Défense pendant 2 rounds** |
| Éclipse | 1 charge de lanterne, jusqu'à son prochain tour | **5 Éclats au lieu de la charge, pendant 2 rounds** |

## Les 3 branches et les 6 voies

| Branche | Nom FR / EN | Style de jeu | Voies |
|---|---|---|---|
| A | Voie du Pas / Path of the Step | Se déplacer soi-même : se téléporter, frapper puis s'éclipser. | A1 Frappe-éclair / Flash Strike · A2 Esquive / Evasion |
| B | Voie du Marionnettiste / Puppeteer's Path | Déplacer les autres : échanger, tirer, repousser alliés et créatures. | B1 Gardien / Warden · B2 Geôlier / Jailer |
| C | Voie de la Lame / Path of the Blade | Dégâts d'ombre à mi-distance, surtout depuis les cases d'ombre. | C1 Traque / Hunt · C2 Ombres tranchantes / Cutting Shadows |

Anneau des voies : A1 Frappe-éclair · A2 Esquive · B1 Gardien · B2 Geôlier · C1 Traque · C2 Ombres
tranchantes, puis C2 touche A1. Passerelles de Lisière : A–B, B–C, C–A.

**Accès retenu** : un nœud de Pénombre s'ouvre avec le nœud de Lisière de sa branche ou la passerelle
voisine ; au-dessus, avec un nœud du palier précédent sur **sa voie ou l'une des deux voies voisines**
de l'anneau (lecture du cadre validée pour cette classe, voir les questions ouvertes).

## Les 28 nœuds

### Racine (niveau 2)

| id | Voie | Type | Nom FR / EN | Effet | PP | 💎 | Accès |
|---|---|---|---|---|---|---|---|
| `passeombre-racine` | — | Talent | **Ombre filante** / Fleeting Shadow | 1 fois par tour, juste après avoir lancé un sort de placement (Pas d'ombre, Échange d'ombres, Ombre tirée), il glisse de 1 case sans action.<br>*EN : Once per turn, right after casting a positioning spell (Shadow Step, Shadow Swap, Shadow Pull), he slides 1 square without an action.* | 1 | — | aucun (obligatoire) |

### Lisière (niveaux 3–5)

| id | Voie | Type | Nom FR / EN | Effet | PP | 💎 | Accès |
|---|---|---|---|---|---|---|---|
| `passeombre-lis-a` | A Voie du Pas | Amélioration | **Pas allongé** / Long Step | Pas d'ombre : portée 4 → 6 cases.<br>*EN : Shadow Step: range 4 → 6 squares.* | 1 | 1 | Ombre filante |
| `passeombre-lis-ab` | passerelle A–B | Exploration | **Passage d'ombre** / Shadow Passage | Exploration, 1 fois par tuile : Pas d'ombre sans Éclat, en emmenant un allié adjacent (franchir un obstacle, atteindre un point de fouille isolé).<br>*EN : Exploration, once per tile: Shadow Step costs no Shard and brings an adjacent ally along (cross an obstacle, reach an isolated search spot).* | 1 | — | Pas allongé ou Ombre tirée |
| `passeombre-lis-b` | B Voie du Marionnettiste | Nouveau sort | **Ombre tirée** / Shadow Pull | Nouveau sort (1 Éclat, portée 4, jet) : la cible est tirée de 3 cases vers lui.<br>*EN : New spell (1 Shard, range 4, roll): the target is pulled 3 squares toward him.* | 1 | 1 | Ombre filante |
| `passeombre-lis-bc` | passerelle B–C | Passif | **Coup bas** / Low Blow | Une créature qu'il vient de déplacer (Échange d'ombres, Ombre tirée) : +2 pour la toucher avec Lame d'ombre ce tour.<br>*EN : A creature he has just moved (Shadow Swap, Shadow Pull): +2 to hit it with Shadow Blade this turn.* | 1 | — | Ombre tirée ou Lame affûtée |
| `passeombre-lis-c` | C Voie de la Lame | Amélioration | **Lame affûtée** / Honed Blade | Lame d'ombre : d6 → d8.<br>*EN : Shadow Blade: d6 → d8.* | 1 | 1 | Ombre filante |
| `passeombre-lis-ca` | passerelle C–A | Exploration | **Œil de nuit** / Night Eye | Exploration : +2 aux tests de fouille et contre les pièges.<br>*EN : Exploration: +2 to search tests and against traps.* | 1 | — | Lame affûtée ou Pas allongé |

### Pénombre (niveaux 6–10)

| id | Voie | Type | Nom FR / EN | Effet | PP | 💎 | Accès |
|---|---|---|---|---|---|---|---|
| `passeombre-pen-a1` | A1 Frappe-éclair | Passif | **Frappe-éclair** / Flash Strike | Une Lame d'ombre lancée juste après un Pas d'ombre : +2 pour toucher et +1 dégât.<br>*EN : A Shadow Blade cast right after a Shadow Step: +2 to hit and +1 damage.* | 1,5 | — | Pas allongé ou Œil de nuit |
| `passeombre-pen-a2` | A2 Esquive | Passif | **Repli d'ombre** / Shadow Retreat | 1 fois par combat, quand une créature l'attaque : il se téléporte de 2 cases avant le jet, l'attaque est perdue.<br>*EN : Once per fight, when a creature attacks him: he teleports 2 squares before the roll and the attack is lost.* | 1,5 | — | Pas allongé ou Passage d'ombre |
| `passeombre-pen-b1` | B1 Gardien | Amélioration | **Échange salvateur** / Saving Swap | Échange d'ombres peut aussi échanger deux autres personnages à portée (alliés ou créature), pas seulement lui.<br>*EN : Shadow Swap can also swap two other characters in range (allies or a creature), not only himself.* | 1,5 | 1 | Ombre tirée ou Passage d'ombre |
| `passeombre-pen-b2` | B2 Geôlier | Amélioration | **Ombre repoussante** / Repelling Shadow | Ombre tirée peut aussi repousser de 3 cases ; une cible poussée contre un obstacle subit d4.<br>*EN : Shadow Pull can also push 3 squares; a target pushed into an obstacle takes d4.* | 1,5 | 1 | Ombre tirée ou Coup bas |
| `passeombre-pen-c1` | C1 Traque | Nouveau sort | **Lame jumelle** / Twin Blade | Nouveau sort (2 Éclats, portée 2, jet) : deux Lames d'ombre contre deux créatures différentes.<br>*EN : New spell (2 Shards, range 2, roll): two Shadow Blades against two different creatures.* | 1,5 | 2 | Lame affûtée ou Coup bas |
| `passeombre-pen-c2` | C2 Ombres tranchantes | Passif | **Lame tapie** / Lurking Blade | Depuis une case d'ombre, Lame d'ombre a +2 pour toucher et +1 de portée.<br>*EN : From a shadow square, Shadow Blade gets +2 to hit and +1 range.* | 1,5 | — | Lame affûtée ou Œil de nuit |

### Profondeurs (niveaux 11–15)

| id | Voie | Type | Nom FR / EN | Effet | PP | 💎 | Accès |
|---|---|---|---|---|---|---|---|
| `passeombre-pro-a1` | A1 Frappe-éclair | Amélioration | **Pas tranchant** / Cutting Step | Pas d'ombre inflige d4 à chaque créature adjacente à sa case d'arrivée.<br>*EN : Shadow Step deals d4 to every creature adjacent to his landing square.* | 2 | 1 | Lame tapie ou Frappe-éclair ou Repli d'ombre |
| `passeombre-pro-a2` | A2 Esquive | Nouveau sort | **Voile d'ombre** / Shadow Veil | Nouveau sort (1 Éclat, auto) : lui et un allié adjacent ont −3 pour être touchés jusqu'à son prochain tour.<br>*EN : New spell (1 Shard, auto): he and an adjacent ally are −3 to be hit until his next turn.* | 2 | 1 | Frappe-éclair ou Repli d'ombre ou Échange salvateur |
| `passeombre-pro-b1` | B1 Gardien | Passif | **Ombre gardienne** / Guardian Shadow | 1 fois par combat, quand un allié à 4 cases va être attaqué : Échange d'ombres gratuit (sans action ni Éclat), il prend sa place et l'attaque le vise à −2.<br>*EN : Once per fight, when an ally within 4 squares is about to be attacked: a free Shadow Swap (no action, no Shard); he takes their place and the attack targets him at −2.* | 2 | — | Repli d'ombre ou Échange salvateur ou Ombre repoussante |
| `passeombre-pro-b2` | B2 Geôlier | Amélioration | **Échange forcé** / Forced Swap | Une créature échangée (Échange d'ombres) ou tirée/repoussée (Ombre tirée) perd son prochain déplacement.<br>*EN : A creature swapped (Shadow Swap) or pulled/pushed (Shadow Pull) loses its next move.* | 2 | 1 | Échange salvateur ou Ombre repoussante ou Lame jumelle |
| `passeombre-pro-c1` | C1 Traque | Passif | **Curée** / Quarry | Contre une créature qu'il a déplacée ce tour ou qui est à moitié PV ou moins : ses Lames ont +1 cran de dé et +1 pour toucher.<br>*EN : Against a creature he moved this turn or at half HP or less: his Blades get +1 die step and +1 to hit.* | 2 | — | Ombre repoussante ou Lame jumelle ou Lame tapie |
| `passeombre-pro-c2` | C2 Ombres tranchantes | Nouveau sort | **Gerbe d'ombre** / Shadow Burst | Nouveau sort (2 Éclats, portée 3, jet) : d6 à chaque créature sur une case d'ombre dans une zone de 3 × 3 cases.<br>*EN : New spell (2 Shards, range 3, roll): d6 to each creature on a shadow square in a 3 × 3 area.* | 2 | 2 | Lame jumelle ou Lame tapie ou Frappe-éclair |

### Cœur du Voile (niveaux 16–20)

| id | Voie | Type | Nom FR / EN | Effet | PP | 💎 | Accès |
|---|---|---|---|---|---|---|---|
| `passeombre-coe-a1` | A1 Frappe-éclair | Passif | **Pas en chaîne** / Chain Step | Quand sa Lame met une créature à 0 PV : Pas d'ombre gratuit (sans action ni Éclat), 1 fois par tour.<br>*EN : When his Blade drops a creature to 0 HP: a free Shadow Step (no action, no Shard), once per turn.* | 2,5 | — | Gerbe d'ombre ou Pas tranchant ou Voile d'ombre |
| `passeombre-coe-a2` | A2 Esquive | Exploration | **Marche-brume** / Mistwalker | Il ne perd pas de Souffle hors de la lumière. En exploration, il peut aller seul jusqu'à 2 tuiles de la lanterne pour fouiller ou repérer.<br>*EN : He loses no Breath outside the light. While exploring, he can go alone up to 2 tiles from the lantern to search or scout.* | 2,5 | — | Pas tranchant ou Voile d'ombre ou Ombre gardienne |
| `passeombre-coe-b1` | B1 Gardien | Nouveau sort | **Refuge d'ombre** / Shadow Haven | Nouveau sort (2 Éclats, auto) : jusqu'à 3 alliés à 6 cases se téléportent sur des cases adjacentes à lui.<br>*EN : New spell (2 Shards, auto): up to 3 allies within 6 squares teleport to squares adjacent to him.* | 2,5 | 2 | Voile d'ombre ou Ombre gardienne ou Échange forcé |
| `passeombre-coe-b2` | B2 Geôlier | Nouveau sort | **Prison d'ombre** / Shadow Prison | Nouveau sort (2 Éclats, portée 4, jet) : une créature (pas un boss) quitte le plateau jusqu'à la fin de son prochain tour, puis revient à sa place (ou à la case libre la plus proche).<br>*EN : New spell (2 Shards, range 4, roll): a creature (not a boss) leaves the board until the end of its next turn, then returns to its square (or the nearest free one).* | 2,5 | 2 | Ombre gardienne ou Échange forcé ou Curée |
| `passeombre-coe-c1` | C1 Traque | Amélioration | **Lame du Voile** / Veil Blade | Lame d'ombre d8 → d10, et Lame jumelle d6 → d8.<br>*EN : Shadow Blade d8 → d10, and Twin Blade d6 → d8.* | 2,5 | 1 | Échange forcé ou Curée ou Gerbe d'ombre |
| `passeombre-coe-c2` | C2 Ombres tranchantes | Amélioration | **Nuit tranchante** / Cutting Night | Gerbe d'ombre d6 → d8 ; les cases adjacentes à lui comptent comme cases d'ombre.<br>*EN : Shadow Burst d6 → d8; squares adjacent to him count as shadow squares.* | 2,5 | 2 | Curée ou Gerbe d'ombre ou Pas tranchant |

### Pouvoirs (niveau 18+, un seul par héros)

| id | Voie | Type | Nom FR / EN | Effet | PP | 💎 | Accès |
|---|---|---|---|---|---|---|---|
| `passeombre-pou-a` | A Voie du Pas | Pouvoir | **Mille pas** / Thousand Steps | Pouvoir, 1 fois par combat, 5 Éclats : jusqu’à la fin du tour, ses Pas d’ombre ne coûtent ni Éclat ni action, et chacun peut être suivi d’une Lame d’ombre gratuite (4 au plus).<br>*EN : Power, once per fight, 5 Shards: until the end of the turn, his Shadow Steps cost no Shard and no action, and each can be followed by a free Shadow Blade (4 at most).* | 5 | 5 | niveau 18, 5 nœuds dans la branche, et Pas en chaîne ou Marche-brume |
| `passeombre-pou-b` | B Voie du Marionnettiste | Pouvoir | **Ballet d'ombres** / Shadow Ballet | Pouvoir, 1 fois par combat, 5 Éclats : il déplace de 3 cases au plus chaque allié et chaque créature non-boss à 6 cases. Les créatures déplacées ont −2 en Défense pendant 2 rounds.<br>*EN : Power, once per fight, 5 Shards: he moves every ally and every non-boss creature within 6 squares up to 3 squares each. Moved creatures get −2 Defense for 2 rounds.* | 5 | 5 | niveau 18, 5 nœuds dans la branche, et Refuge d'ombre ou Prison d'ombre |
| `passeombre-pou-c` | C Voie de la Lame | Pouvoir | **Éclipse** / Eclipse | Pouvoir, 1 fois par combat, 5 Éclats (plus de charge de lanterne) : pendant 2 rounds, toute la tuile compte comme cases d’ombre, et sa Lame d’ombre frappe chaque créature à 3 cases.<br>*EN : Power, once per fight, 5 Shards (no lantern charge any more): for 2 rounds, the whole tile counts as shadow squares, and his Shadow Blade hits every creature within 3 squares.* | 5 | 5 | niveau 18, 5 nœuds dans la branche, et Lame du Voile ou Nuit tranchante |

## Budget de la classe

| Palier | Nœuds | Somme PP | Cible | Moyenne par nœud | Écart |
|---|---|---|---|---|---|
| Racine | 1 | 1 | 1 | 1 | 0 % |
| Lisière | 6 | 6 | 6 | 1 | 0 % |
| Pénombre | 6 | 9 | 9 | 1,5 | 0 % |
| Profondeurs | 6 | 12 | 12 | 2 | 0 % |
| Cœur du Voile | 6 | 15 | 15 | 2,5 | 0 % |
| Pouvoir | 3 | 15 | 15 | 5 | 0 % |
| **Total** | 28 | 58 | 58 | | |

Chaque nœud est chiffré à la cible de son palier. Estimation des nœuds les plus incertains, à vérifier
par simulation :

- **Mille pas** (pouvoir A) : il coûte 5 Éclats, puis donne jusqu'à 4 Lames d'ombre gratuites (d10 avec
  Lame du Voile, +2 et +1 dégât avec Frappe-éclair) et autant de téléportations en un tour. Il reste
  le plus offensif des 3 pouvoirs : à surveiller en simulation.
- **Pas en chaîne** (Cœur A1) : la valeur dépend du nombre de petites créatures. C'est fort contre les
  groupes, presque nul contre un boss seul.
- **Ombre gardienne** (Profondeurs B1) et **Prison d'ombre** (Cœur B2) : ce sont des effets de contrôle,
  difficiles à chiffrer en PP. Il faut les comparer au Rempart (Défi, Mur de force).
- **Marche-brume** (Cœur A2) : son effet en exploration dépend des futures missions (tuiles dans la brume,
  passages secrets).
- **Éclipse** (pouvoir C) : 5 Éclats, 2 rounds. Elle touche toutes les créatures à 3 cases avec la Lame
  (d10 si Lame du Voile est prise), à chaque Lame lancée pendant ces 2 rounds.

## Arbres types pour les simulations

### Spécialisé : Voie du Pas

| Niveau | Nœud | Palier | PP |
|---|---|---|---|
| 2 | Ombre filante (`racine`) | Racine | 1 |
| 3 | Pas allongé (`lis-a`) | Lisière | 1 |
| 4 | Passage d'ombre (`lis-ab`) | Lisière | 1 |
| 5 | Œil de nuit (`lis-ca`) | Lisière | 1 |
| 6 | Frappe-éclair (`pen-a1`) | Pénombre | 1,5 |
| 7 | Repli d'ombre (`pen-a2`) | Pénombre | 1,5 |
| 8 | Échange salvateur (`pen-b1`) | Pénombre | 1,5 |
| 9 | Lame tapie (`pen-c2`) | Pénombre | 1,5 |
| 10 | Lame affûtée (`lis-c`) | Lisière | 1 |
| 11 | Pas tranchant (`pro-a1`) | Profondeurs | 2 |
| 12 | Voile d'ombre (`pro-a2`) | Profondeurs | 2 |
| 13 | Gerbe d'ombre (`pro-c2`) | Profondeurs | 2 |
| 14 | Ombre gardienne (`pro-b1`) | Profondeurs | 2 |
| 15 | Curée (`pro-c1`) | Profondeurs | 2 |
| 16 | Pas en chaîne (`coe-a1`) | Cœur du Voile | 2,5 |
| 17 | Marche-brume (`coe-a2`) | Cœur du Voile | 2,5 |
| 18 | Mille pas (`pou-a`) | Pouvoir | 5 |
| 19 | Nuit tranchante (`coe-c2`) | Cœur du Voile | 2,5 |
| 20 | Refuge d'ombre (`coe-b1`) | Cœur du Voile | 2,5 |

PP cumulés : niveau 5 = 4, niveau 10 = 11, niveau 15 = 21, niveau 20 = 36. Vérifié par la maquette (accès, niveaux, pouvoir) : conforme au cadre.

### Mélangé : Marionnettiste et Lame

| Niveau | Nœud | Palier | PP |
|---|---|---|---|
| 2 | Ombre filante (`racine`) | Racine | 1 |
| 3 | Ombre tirée (`lis-b`) | Lisière | 1 |
| 4 | Lame affûtée (`lis-c`) | Lisière | 1 |
| 5 | Coup bas (`lis-bc`) | Lisière | 1 |
| 6 | Ombre repoussante (`pen-b2`) | Pénombre | 1,5 |
| 7 | Lame jumelle (`pen-c1`) | Pénombre | 1,5 |
| 8 | Échange salvateur (`pen-b1`) | Pénombre | 1,5 |
| 9 | Lame tapie (`pen-c2`) | Pénombre | 1,5 |
| 10 | Œil de nuit (`lis-ca`) | Lisière | 1 |
| 11 | Échange forcé (`pro-b2`) | Profondeurs | 2 |
| 12 | Curée (`pro-c1`) | Profondeurs | 2 |
| 13 | Ombre gardienne (`pro-b1`) | Profondeurs | 2 |
| 14 | Gerbe d'ombre (`pro-c2`) | Profondeurs | 2 |
| 15 | Voile d'ombre (`pro-a2`) | Profondeurs | 2 |
| 16 | Prison d'ombre (`coe-b2`) | Cœur du Voile | 2,5 |
| 17 | Lame du Voile (`coe-c1`) | Cœur du Voile | 2,5 |
| 18 | Ballet d'ombres (`pou-b`) | Pouvoir | 5 |
| 19 | Nuit tranchante (`coe-c2`) | Cœur du Voile | 2,5 |
| 20 | Refuge d'ombre (`coe-b1`) | Cœur du Voile | 2,5 |

PP cumulés : niveau 5 = 4, niveau 10 = 11, niveau 15 = 21, niveau 20 = 36. Vérifié par la maquette (accès, niveaux, pouvoir) : conforme au cadre.

Pour les simulations aux niveaux 1, 5, 10, 15 et 20, on prend les nœuds jusqu'au niveau voulu (aucun au niveau 1).

## Questions ouvertes

1. **Lecture de la règle d'accès** (cadre §2) : « un nœud de sa voie ou de la voie voisine reliée par un trait ».
   Pour cette classe, on a retenu **les deux voies voisines** de l'anneau (A2 s'ouvre depuis A1, A2 ou B1).
   Cette lecture doit être la même pour les 6 classes : à confirmer dans le cadre commun.
2. **Points dans un palier plus bas** : les deux arbres types s'en servent au niveau 10 (Lame affûtée pour le
   spécialisé, Œil de nuit pour le mélangé), car seuls 4 nœuds de Pénombre leur sont accessibles. Le cadre le permet (§2), mais ça
   veut dire qu'un spécialiste doit sortir de sa branche dès la Pénombre. C'est voulu ?
3. **Cases d'ombre** : la définition (adjacente à un obstacle ou à une créature) est propre au Passe-Ombre.
   Elle demande à l'appli de les afficher.
4. **Éclipse et la lanterne** : *tranchée* par la règle commune. Éclipse coûte 5 Éclats et non plus une charge.
5. **Ombre tirée** n'est pas encore validée dans la collection Sorts (`valide: false`). L'arbre la place en
   Lisière B, avec l'effet actuel de la bible.
6. **Nom de la classe** : « Passe-Ombre / Shadowstep » est toujours à revoir (sujet s68).
7. **Mille pas** : *tranchée*. Le renfort de la règle commune lui donnait 5 Lames gratuites, ce qui était
   trop fort. Le porteur du projet a validé le repli à **4 Lames au plus** (bible, `passeombre-pou-a`).
8. **Règle commune hors du tronc** : le §4 « Coût des sorts en Éclats » est sur la branche
   `arbres/elementaliste`, pas encore sur la branche principale. Cet arbre suit ce qui est déjà dans la bible.
