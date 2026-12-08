# Arbre de progression : le Tisseur

> Proposé le 2026-11-30, construit question par question. Suit le cadre commun `docs/progression.md` (v0.1).
> Maquette interactive : [tisseur.html](tisseur.html). Bible : collection `data/projet/arbres` (ids `tisseur-…`), sujet s64.

Rappel de la classe : soutien, magie des liens de lumière (soigne, renforce, entrave). Sorts de départ : Lien de vie, Lien de force, Lien léger. Plafond d'Éclats : 11.


## Jeu à deux : nœud duo (proposition à valider)

> **Jeu à deux (2026-12-08, [duo.md](../duo.md))** : au niveau 1, PV 12, Défense 1, Maîtrise 11, Éclats 6, Instinct 11 (les +3 PV du jeu à deux font partie des PV de base). Les liens doivent pouvoir se lancer sur soi (duo.md §4).
> Les nœuds de l'arbre ci-dessous ne sont pas encore revus pour le jeu à deux.

Chaque arbre reçoit un **nœud duo** à la Lisière (1 PP), qui marche avec n'importe quelle classe partenaire
et remplace une passerelle ou une aptitude peu utile à deux (duo.md §5). Le nœud remplacé reste à choisir
dans la conversation de la classe.

- **Fil partagé** — Passif : quand son partenaire a touché une créature ce round, le Lien de vie du Tisseur sur cette créature inflige d6 + 1 ; s'il soigne le partenaire juste après l'avoir renforcé, il soigne d6 + 1.

## Branches

| Branche | Nom FR / EN | Style de jeu | Voies |
|---|---|---|---|
| A | **Vie** / Life | Soigner, relever, rendre du Souffle. | A1 Soin (Mending), A2 Souffle (Breath) |
| B | **Force** / Strength | Renforcer les alliés : toucher, vitesse, dégâts. | B1 Garde (Guard), B2 Ardeur (Ardor) |
| C | **Entrave** / Binding | Retenir et affaiblir les créatures. | C1 Nœuds (Knots), C2 Fils (Threads) |

Anneau des voies : A1 Soin, A2 Souffle, B1 Garde, B2 Ardeur, C1 Nœuds, C2 Fils, puis retour à A1. Passerelles de Lisière : Vie–Force (Élan vital), Force–Entrave (Fil tendu), Entrave–Vie (Lien drainant).

Accès lu comme un **anneau à 2 voisines** : un nœud s'ouvre avec, au palier d'avant, un nœud de sa voie ou de l'une des 2 voies voisines (choix validé, voir les questions ouvertes).

## Coût des sorts en Éclats

Règle commune ajoutée au cadre le 2026-11-30 (`docs/progression.md` §4, écrite sur la branche `arbres/elementaliste` ; synthèse dans `docs/arbres/couts-communs.md`) :

- un nouveau sort coûte au plus 1 Éclat (départ), 2 (Lisière), 3 (Pénombre), 4 (Profondeurs) ou 5 (Cœur du Voile) ;
- une amélioration coûte au plus 1 Éclat de plus que la version d'avant ;
- un pouvoir coûte environ les deux tiers de la réserve au niveau 18 (Tisseur : 5 Éclats sur 9), et il est renforcé d'environ moitié.

Le coût 💎 est noté sur chaque nœud qui donne ou modifie un sort, et sur les pouvoirs. Aucun sort du Tisseur ne dépasse ces plafonds. Pour Entrave durable, le coût noté (1) est celui d'Entrave ; Toile garde son coût de 2.

## Les 28 nœuds

### Racine (niveau 2)

#### `tisseur-racine` · Lien partagé / *Shared bond*

- **Palier** : Racine · **Voie** : — · **Type** : Talent de classe · **Coût** : — · **Budget** : 1 PP (cible 1) · **Prérequis** : —
- **FR** : 1 fois par combat, quand tu lances un Lien sur un allié (Lien de vie, Lien de force, Lien léger), un 2e allié adjacent à la cible reçoit le même effet. Un Lien de force partagé ne dure sur le 2e allié que jusqu'à la fin du round suivant.
- **EN** : Once per fight, when you cast a Bond on an ally (Life bond, Strength bond, Light bond), a second ally adjacent to the target gets the same effect. A shared Strength bond only lasts on the second ally until the end of the next round.

### Lisière (niveaux 3 à 5)

#### `tisseur-lis-a` · Réveil / *Awaken*

- **Palier** : Lisière · **Voie** : A · Vie · **Type** : Nouveau sort · **Coût** : 💎 2 Éclats · **Budget** : 1 PP (cible 1) · **Prérequis** : `racine`
- **FR** : Nouveau sort (2 Éclats, auto, allié à 4 cases) : l'allié sort de la torpeur (il revient à 1 Souffle) et perd un effet négatif.
- **EN** : New spell (2 Shards, auto, ally within 4): the ally wakes from torpor (back to 1 Breath) and loses one negative effect.
- *Calcul* : Sort « plus tard » de la bible (reveil), repris tel quel.

#### `tisseur-lis-b` · Lien de garde / *Guard bond*

- **Palier** : Lisière · **Voie** : B · Force · **Type** : Nouveau sort · **Coût** : 💎 1 Éclat · **Budget** : 1 PP (cible 1) · **Prérequis** : `racine`
- **FR** : Nouveau sort (1 Éclat, auto, allié à 4 cases ou soi) : +1 Défense jusqu'à la fin du round suivant.
- **EN** : New spell (1 Shard, auto, ally within 4 or self): +1 Defense until the end of the next round.

#### `tisseur-lis-c` · Entrave / *Bind*

- **Palier** : Lisière · **Voie** : C · Entrave · **Type** : Nouveau sort · **Coût** : 💎 1 Éclat · **Budget** : 1 PP (cible 1) · **Prérequis** : `racine`
- **FR** : Nouveau sort (1 Éclat, jet, 4 cases) : la créature ne peut pas se déplacer à son prochain tour.
- **EN** : New spell (1 Shard, roll, range 4): the creature can't move on its next turn.
- *Calcul* : Sort « plus tard » de la bible (entrave), repris tel quel.

#### `tisseur-lis-ab` · Élan vital / *Vital surge*

- **Palier** : Lisière · **Voie** : A–B (passerelle) · **Type** : Passif de combat · **Coût** : — · **Budget** : 1 PP (cible 1) · **Prérequis** : `lis-a` ou `lis-b`
- **FR** : Passif : l'allié soigné par Lien de vie gagne +1 case à son prochain déplacement.
- **EN** : Passive: an ally healed by Life bond gets +1 square on their next move.

#### `tisseur-lis-bc` · Fil tendu / *Taut thread*

- **Palier** : Lisière · **Voie** : B–C (passerelle) · **Type** : Passif de combat · **Coût** : — · **Budget** : 1 PP (cible 1) · **Prérequis** : `lis-b` ou `lis-c`
- **FR** : Passif : tes alliés ont +1 pour toucher une créature entravée.
- **EN** : Passive: your allies get +1 to hit a bound creature.

#### `tisseur-lis-ca` · Lien drainant / *Draining bond*

- **Palier** : Lisière · **Voie** : C–A (passerelle) · **Type** : Passif de combat · **Coût** : — · **Budget** : 1 PP (cible 1) · **Prérequis** : `lis-c` ou `lis-a`
- **FR** : Passif : quand ton Lien de vie blesse une créature, un allié à 4 cases (ou toi) regagne 1 PV.
- **EN** : Passive: when your Life bond hurts a creature, an ally within 4 (or you) regains 1 HP.

### Pénombre (niveaux 6 à 10)

#### `tisseur-pen-a1` · Lien de vie ample / *Wide life bond*

- **Palier** : Pénombre · **Voie** : A1 · Soin · **Type** : Amélioration · **Coût** : 💎 1 Éclat · **Budget** : 1,5 PP (cible 1,5) · **Prérequis** : `lis-a` ou `lis-ca`
- **FR** : Lien de vie passe de d6 à d8 (soin ou dégâts) et à 5 cases de portée.
- **EN** : Life bond goes from d6 to d8 (healing or damage) and to range 5.
- *Calcul* : 1 cran de dé (1 PP) + 1 case de portée (0,5 PP).

#### `tisseur-pen-a2` · Fil d’air / *Thread of air*

- **Palier** : Pénombre · **Voie** : A2 · Souffle · **Type** : Exploration · **Coût** : — · **Budget** : 1,5 PP (cible 1,5) · **Prérequis** : `lis-a` ou `lis-ab`
- **FR** : 2 fois par mission, sans action (en exploration ou en combat) : chaque héros à 4 cases de toi regagne 1 Souffle.
- **EN** : Twice per mission, without an action (exploring or in combat): every hero within 4 of you regains 1 Breath.
- *Calcul* : « Un Souffle rendu à tous 1 fois par mission » vaut 1 PP ; 2 fois = 1,5 PP.

#### `tisseur-pen-b1` · Fil de lanterne / *Lantern thread*

- **Palier** : Pénombre · **Voie** : B1 · Garde · **Type** : Exploration · **Coût** : — · **Budget** : 1,5 PP (cible 1,5) · **Prérequis** : `lis-b` ou `lis-ab`
- **FR** : La balise d'un allié à 4 cases (ou la tienne) tient 2 tours de plus. 1 fois par mission, sans action : +2 charges à la grande lanterne.
- **EN** : The beacon of an ally within 4 (or yours) lasts 2 more turns. Once per mission, without an action: +2 charges to the great lantern.
- *Calcul* : +2 charges 1 fois par mission (1 PP) + balise (0,5 PP).

#### `tisseur-pen-b2` · Lien de force ardent / *Ardent strength bond*

- **Palier** : Pénombre · **Voie** : B2 · Ardeur · **Type** : Amélioration · **Coût** : 💎 1 Éclat · **Budget** : 1,5 PP (cible 1,5) · **Prérequis** : `lis-b` ou `lis-bc`
- **FR** : Lien de force donne aussi +1 aux dégâts, et sa portée passe à 6 cases.
- **EN** : Strength bond also gives +1 damage, and its range goes to 6.
- *Calcul* : +1 dégât ≈ 1 cran de dé (1 PP) + 2 cases (0,5 PP).

#### `tisseur-pen-c1` · Entrave serrée / *Tight bind*

- **Palier** : Pénombre · **Voie** : C1 · Nœuds · **Type** : Amélioration · **Coût** : 💎 1 Éclat · **Budget** : 1,5 PP (cible 1,5) · **Prérequis** : `lis-c` ou `lis-bc`
- **FR** : Entrave passe à 6 cases, et la créature entravée a aussi −2 à ses attaques pendant son prochain tour.
- **EN** : Bind goes to range 6, and the bound creature also gets −2 to its attacks on its next turn.

#### `tisseur-pen-c2` · Fil d’entrave / *Binding thread*

- **Palier** : Pénombre · **Voie** : C2 · Fils · **Type** : Nouveau sort · **Coût** : 💎 1 Éclat · **Budget** : 1,5 PP (cible 1,5) · **Prérequis** : `lis-c` ou `lis-ca`
- **FR** : Nouveau sort (1 Éclat, jet, 5 cases) : d6 de dégâts, et la créature a −1 case à son prochain déplacement.
- **EN** : New spell (1 Shard, roll, range 5): d6 damage, and the creature gets −1 square on its next move.
- *Calcul* : Reprend le sort « plus tard » Fil de lumière (d4, 4 cases), retravaillé.

### Profondeurs (niveaux 11 à 15)

#### `tisseur-pro-a1` · Lien de vie rebondissant / *Bouncing life bond*

- **Palier** : Profondeurs · **Voie** : A1 · Soin · **Type** : Amélioration · **Coût** : 💎 1 Éclat · **Budget** : 2 PP (cible 2) · **Prérequis** : `pen-a1` ou `pen-c2` ou `pen-a2`
- **FR** : Quand Lien de vie soigne un allié, il soigne aussi d4 PV à un 2e allié à 2 cases de la cible.
- **EN** : When Life bond heals an ally, it also heals d4 HP to a second ally within 2 of the target.
- *Calcul* : +1 cible (0,5 PP) avec un soin d4 en plus (1,5 PP).

#### `tisseur-pro-a2` · Réveil vif / *Quick awaken*

- **Palier** : Profondeurs · **Voie** : A2 · Souffle · **Type** : Amélioration · **Coût** : 💎 1 Éclat · **Budget** : 2 PP (cible 2) · **Prérequis** : `pen-a2` ou `pen-a1` ou `pen-b1`
- **FR** : Réveil coûte 1 Éclat au lieu de 2, et l'allié réveillé regagne aussi d6 PV.
- **EN** : Awaken costs 1 Shard instead of 2, and the awakened ally also regains d6 HP.
- *Calcul* : −1 Éclat sur un sort à 2 (1 PP) + un soin d6 (1 PP).

#### `tisseur-pro-b1` · Lien de garde tenace / *Steadfast guard bond*

- **Palier** : Profondeurs · **Voie** : B1 · Garde · **Type** : Amélioration · **Coût** : 💎 1 Éclat · **Budget** : 2 PP (cible 2) · **Prérequis** : `pen-b1` ou `pen-a2` ou `pen-b2`
- **FR** : Lien de garde donne +2 Défense et dure tout le combat. Un seul Lien de garde actif à la fois : le relancer le déplace.
- **EN** : Guard bond gives +2 Defense and lasts the whole fight. Only one Guard bond active at a time: casting it again moves it.
- *Calcul* : Même schéma que Lien de force (soutien long, un seul actif).

#### `tisseur-pro-b2` · Double lien / *Double bond*

- **Palier** : Profondeurs · **Voie** : B2 · Ardeur · **Type** : Passif de combat · **Coût** : — · **Budget** : 2 PP (cible 2) · **Prérequis** : `pen-b2` ou `pen-b1` ou `pen-c1`
- **FR** : Passif : tu peux garder 2 Liens de force actifs à la fois, sur 2 alliés différents.
- **EN** : Passive: you can keep 2 Strength bonds active at once, on 2 different allies.
- *Calcul* : Un 2e allié à +2 pour toucher tout le combat.

#### `tisseur-pro-c1` · Toile / *Web*

- **Palier** : Profondeurs · **Voie** : C1 · Nœuds · **Type** : Nouveau sort · **Coût** : 💎 2 Éclats · **Budget** : 2 PP (cible 2) · **Prérequis** : `pen-c1` ou `pen-b2` ou `pen-c2`
- **FR** : Nouveau sort (2 Éclats, 5 cases) : vise une zone de 2 × 2 cases ; chaque créature dedans est entravée (un jet par créature).
- **EN** : New spell (2 Shards, range 5): targets a 2 × 2 area; every creature in it is bound (one roll per creature).

#### `tisseur-pro-c2` · Fils sensibles / *Sensing threads*

- **Palier** : Profondeurs · **Voie** : C2 · Fils · **Type** : Exploration · **Coût** : — · **Budget** : 2 PP (cible 2) · **Prérequis** : `pen-c2` ou `pen-c1` ou `pen-a1`
- **FR** : +2 aux tests pour détecter et désamorcer les pièges. 1 fois par mission, au début d'un combat, tu entraves une créature de ton choix sans jet.
- **EN** : +2 to tests to detect and disarm traps. Once per mission, at the start of a fight, you bind a creature of your choice without a roll.
- *Calcul* : +2 à un type de test (1 PP) + un effet 1 fois par mission (1 PP).

### Cœur du Voile (niveaux 16 à 20)

#### `tisseur-coe-a1` · Lumière de vie / *Light of life*

- **Palier** : Cœur du Voile · **Voie** : A1 · Soin · **Type** : Nouveau sort · **Coût** : 💎 2 Éclats · **Budget** : 2,5 PP (cible 2,5) · **Prérequis** : `pro-a1` ou `pro-c2` ou `pro-a2`
- **FR** : Nouveau sort (2 Éclats, auto) : chaque allié à 2 cases de toi (et toi) regagne d8 PV.
- **EN** : New spell (2 Shards, auto): every ally within 2 of you (and you) regains d8 HP.
- *Calcul* : Soin d8 de zone, environ 3 cibles ; le coût de 2 Éclats freine.

#### `tisseur-coe-a2` · Cordée / *Roped together*

- **Palier** : Cœur du Voile · **Voie** : A2 · Souffle · **Type** : Exploration · **Coût** : — · **Budget** : 2,5 PP (cible 2,5) · **Prérequis** : `pro-a2` ou `pro-a1` ou `pro-b1`
- **FR** : Passif : les héros à 2 cases de toi ne perdent pas de Souffle hors de la lumière (en exploration et en combat).
- **EN** : Passive: heroes within 2 of you lose no Breath outside the light (exploring and in combat).
- *Calcul* : Fort en exploration, nul si le groupe reste dans la lumière. À vérifier en jeu.

#### `tisseur-coe-b1` · Dôme de fils / *Dome of threads*

- **Palier** : Cœur du Voile · **Voie** : B1 · Garde · **Type** : Nouveau sort · **Coût** : 💎 2 Éclats · **Budget** : 2,5 PP (cible 2,5) · **Prérequis** : `pro-b1` ou `pro-a2` ou `pro-b2`
- **FR** : Nouveau sort (2 Éclats, auto) : tous les alliés à 2 cases de toi (et toi) ont +2 Défense jusqu'à la fin du round suivant.
- **EN** : New spell (2 Shards, auto): every ally within 2 of you (and you) gets +2 Defense until the end of the next round.

#### `tisseur-coe-b2` · Frappe tissée / *Woven strike*

- **Palier** : Cœur du Voile · **Voie** : B2 · Ardeur · **Type** : Passif de combat · **Coût** : — · **Budget** : 2,5 PP (cible 2,5) · **Prérequis** : `pro-b2` ou `pro-b1` ou `pro-c1`
- **FR** : Passif : les alliés sous ton Lien de force montent leurs dés de dégâts d'un cran (d6 → d8…).
- **EN** : Passive: allies under your Strength bond raise their damage dice one step (d6 → d8…).
- *Calcul* : Avec Double lien, 2 alliés : à surveiller en simulation.

#### `tisseur-coe-c1` · Entrave durable / *Lasting bind*

- **Palier** : Cœur du Voile · **Voie** : C1 · Nœuds · **Type** : Amélioration · **Coût** : 💎 1 Éclat · **Budget** : 2,5 PP (cible 2,5) · **Prérequis** : `pro-c1` ou `pro-b2` ou `pro-c2`
- **FR** : Entrave (et Toile) dure 2 tours de la créature au lieu d'un.
- **EN** : Bind (and Web) lasts 2 of the creature's turns instead of one.
- *Calcul* : Double l'effet de contrôle ; à vérifier contre les boss.

#### `tisseur-coe-c2` · Fil vampire / *Vampire thread*

- **Palier** : Cœur du Voile · **Voie** : C2 · Fils · **Type** : Amélioration · **Coût** : 💎 1 Éclat · **Budget** : 2,5 PP (cible 2,5) · **Prérequis** : `pro-c2` ou `pro-c1` ou `pro-a1`
- **FR** : Fil d'entrave passe à d8, et l'allié le plus blessé à 4 cases regagne la moitié des dégâts infligés (arrondie au-dessus).
- **EN** : Binding thread goes to d8, and the most wounded ally within 4 regains half the damage dealt (rounded up).

### Pouvoirs (niveau 18, 1 seul)

#### `tisseur-pou-a` · Grand tissage / *Great weaving*

- **Palier** : Pouvoirs · **Voie** : A · Vie · **Type** : Pouvoir · **Coût** : 💎 5 Éclats · **Budget** : 5 PP (cible 5) · **Prérequis** : niveau 18 et au moins 5 nœuds de la branche (passerelles comprises)
- **FR** : Pouvoir, 1 fois par combat, 5 Éclats, 1 action : tous les alliés à 4 cases de toi (et toi) regagnent 3d6 PV et sortent de la torpeur.
- **EN** : Power, once per fight, 5 Shards, 1 action: every ally within 4 of you (and you) regains 3d6 HP and wakes from torpor.

#### `tisseur-pou-b` · Unisson / *Unison*

- **Palier** : Pouvoirs · **Voie** : B · Force · **Type** : Pouvoir · **Coût** : 💎 5 Éclats · **Budget** : 5 PP (cible 5) · **Prérequis** : niveau 18 et au moins 5 nœuds de la branche (passerelles comprises)
- **FR** : Pouvoir, 1 fois par combat, 5 Éclats, 1 action : chaque allié à 6 cases de toi joue tout de suite 1 action en plus.
- **EN** : Power, once per fight, 5 Shards, 1 action: every ally within 6 of you immediately takes 1 extra action.

#### `tisseur-pou-c` · Grande toile / *Great web*

- **Palier** : Pouvoirs · **Voie** : C · Entrave · **Type** : Pouvoir · **Coût** : 💎 5 Éclats · **Budget** : 5 PP (cible 5) · **Prérequis** : niveau 18 et au moins 5 nœuds de la branche (passerelles comprises)
- **FR** : Pouvoir, 1 fois par combat, 5 Éclats, 1 action : les créatures à 6 cases de toi ne peuvent ni bouger ni attaquer à leur prochain tour. Un boss fait un jet à −3 pour y échapper.
- **EN** : Power, once per fight, 5 Shards, 1 action: creatures within 6 of you can neither move nor attack on their next turn. A boss rolls at −3 to escape it.

## Aptitudes d'exploration (au moins 1 par branche)

- Vie : Fil d’air (`pen-a2`), Cordée (`coe-a2`)
- Force : Fil de lanterne (`pen-b1`)
- Entrave : Fils sensibles (`pro-c2`)

## Budget de la classe

| Palier | Nœuds | Somme PP | Cible | Moyenne par nœud | Écart |
|---|---|---|---|---|---|
| Racine | 1 | 1 | 1 | 1 | 0 % |
| Lisière | 6 | 6 | 6 | 1 | 0 % |
| Pénombre | 6 | 9 | 9 | 1,5 | 0 % |
| Profondeurs | 6 | 12 | 12 | 2 | 0 % |
| Cœur du Voile | 6 | 15 | 15 | 2,5 | 0 % |
| Pouvoirs | 3 | 15 | 15 | 5 | 0 % |
| **Total** | 28 | 58 | 58 | | 0 % |

Tous les nœuds sont estimés pile à la cible de leur palier. Ces chiffres sont des **estimations au barème du cadre** ; aucune simulation n'a encore tourné. Les nœuds marqués « à surveiller » sont listés plus bas.

## Arbres types (pour les simulations)

### Spécialisé : Guérisseur (Vie)

| Jusqu'au niveau | Nœuds pris (dans l'ordre) |
|---|---|
| 2 | Lien partagé (`racine`) |
| 5 | Réveil (`lis-a`), Élan vital (`lis-ab`), Lien drainant (`lis-ca`) |
| 10 | Lien de vie ample (`pen-a1`), Fil d’air (`pen-a2`), Fil de lanterne (`pen-b1`), Fil d’entrave (`pen-c2`), Lien de garde (`lis-b`) |
| 15 | Lien de vie rebondissant (`pro-a1`), Réveil vif (`pro-a2`), Fils sensibles (`pro-c2`), Lien de garde tenace (`pro-b1`), Toile (`pro-c1`) |
| 20 | Lumière de vie (`coe-a1`), Cordée (`coe-a2`), Grand tissage (`pou-a`), Fil vampire (`coe-c2`), Dôme de fils (`coe-b1`) |

### Mélangé : Tisserand de combat (Force + Entrave)

| Jusqu'au niveau | Nœuds pris (dans l'ordre) |
|---|---|
| 2 | Lien partagé (`racine`) |
| 5 | Lien de garde (`lis-b`), Fil tendu (`lis-bc`), Entrave (`lis-c`) |
| 10 | Lien de force ardent (`pen-b2`), Entrave serrée (`pen-c1`), Fil d’entrave (`pen-c2`), Fil de lanterne (`pen-b1`), Lien drainant (`lis-ca`) |
| 15 | Double lien (`pro-b2`), Toile (`pro-c1`), Fils sensibles (`pro-c2`), Lien de garde tenace (`pro-b1`), Lien de vie rebondissant (`pro-a1`) |
| 20 | Entrave durable (`coe-c1`), Frappe tissée (`coe-b2`), Grande toile (`pou-c`), Fil vampire (`coe-c2`), Dôme de fils (`coe-b1`) |

Les deux arbres ont 19 nœuds au niveau 20 (sans point bonus) et respectent les règles d'accès (vérifié par script). Le pouvoir est pris au niveau 18, avec au moins 5 nœuds dans sa branche. Pour les simulations aux niveaux 1, 5, 10, 15 et 20, on prend les nœuds jusqu'à la ligne du niveau (niveau 1 : aucun nœud).

## Questions ouvertes

1. **Lecture du voisinage** (cadre §2) : « la voie voisine reliée par un trait » est lue ici comme un anneau à 2 voisines (A2 s'ouvre depuis A1, A2 ou B1). Choix validé pour le Tisseur, mais il vaut mieux que les 6 classes le lisent de la même façon. À préciser dans le cadre ?
2. **Un seul soutien actif par lanceur** (règles figées v0.3) : *Double lien* (2 Liens de force à la fois) et *Lien partagé* (un 2e allié reçoit le Lien de force pendant 1 round) font exception à cette règle. Ces exceptions sont voulues, mais à confirmer.
3. **Lien de garde tenace** dure tout le combat comme Lien de force. Il faut décider si les deux comptent comme un seul « soutien actif » ou séparément (ici : séparément).
4. **À surveiller en simulation** : *Frappe tissée* avec *Double lien* (2 alliés aux dés montés d'un cran), *Entrave durable* et *Grande toile* contre les boss, *Unisson* dans un groupe de 5 (5 actions en plus), et *Cordée*, qui ne vaut rien si le groupe reste dans la lumière.
5. **Fil de lumière** : le sort « plus tard » de la bible (`fil-lumiere`) est remplacé par *Fil d'entrave* dans l'arbre. Il faudra mettre à jour ou retirer sa fiche dans la collection Sorts.
6. **Lien léger** n'a pas d'amélioration dans l'arbre (seule la racine le touche). C'est un choix, à revoir si le sort paraît faible à haut niveau.
7. **Pouvoirs payants** (règle commune) : Grand tissage passe à 3d6 PV, Unisson passe de 4 à 6 cases, et Grande toile va à 6 cases avec un jet du boss à −3. Ces renforts ont été écrits par la conversation de l'Élémentaliste. **Tranché** (bible, version 3 de `tisseur-pou-b`, validé d'après la conversation de l'Élémentaliste) : le premier renfort d'Unisson (une 2e action en plus au round suivant, soit jusqu'à 10 actions pour un groupe de 5) a été abandonné. Il reste 1 action en plus, mais pour les alliés à 6 cases au lieu de 4.
