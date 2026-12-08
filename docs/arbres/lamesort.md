# Arbre de progression : le Lamesort (v0.1)

> Proposition construite le 30/11/2026, suivant le cadre commun [docs/progression.md](../progression.md) (v0.1).
> Maquette interactive : [lamesort.html](lamesort.html), avec un bouton FR/EN et les arbres types à surligner.
> Bible : collection `data/projet/arbres` (ids `lamesort-…`, même format que les autres classes), sujet s65, et les 6 sorts nouveaux
> ajoutés à `data/projet/sorts` (non validés, `ordre` 14.1 à 14.6).
> Coûts en Éclats (💎) : règle commune du 30/11/2026 (cadre commun §4, « Coût des sorts en Éclats »), voir §3 bis.

Le Lamesort combat au corps à corps avec des armes de lumière invoquées qui changent de forme.
Sorts de départ :

- **Lame** : 1 Éclat, d8 ;
- **Marteau** : 1 Éclat, d6, repousse de 2 cases, la cible perd son prochain déplacement (« sonnée ») ;
- **Lance** : 1 Éclat, d6 aux créatures alignées sur 2 cases.


## Jeu à deux : nœud duo (proposition à valider)

> **Jeu à deux (2026-12-08, [duo.md](../duo.md))** : au niveau 1, PV 13, Défense 2, Maîtrise 12, Éclats 5, Instinct 9 (les +3 PV du jeu à deux font partie des PV de base). Piste d'autonomie : un peu de survie propre, parade ou soin léger en frappant (duo.md §4).
> Les nœuds de l'arbre ci-dessous ne sont pas encore revus pour le jeu à deux.

Chaque arbre reçoit un **nœud duo** à la Lisière (1 PP), qui marche avec n'importe quelle classe partenaire
et remplace une passerelle ou une aptitude peu utile à deux (duo.md §5). Le nœud remplacé reste à choisir
dans la conversation de la classe.

- **Tenaille** — Passif : quand il attaque au corps à corps une créature adjacente à son partenaire ou au familier de son partenaire, son attaque fait un cran de dé de plus.

## 1. Branches et racine

| Branche | FR | EN | Style de jeu | Voie 1 | Voie 2 |
|---|---|---|---|---|---|
| A | Lame | Blade | Vitesse, attaques multiples, parade | A1 Danse (Dance) : mobilité, frapper en se déplaçant | A2 Parade (Parry) : bloquer, riposter, protéger un voisin |
| B | Marteau | Hammer | Contrôle : repousser, sonner, briser | B1 Briseur (Breaker) : briser la Défense, gros coups, zone | B2 Gardien (Warden) : protéger les alliés, dégager |
| C | Lance | Spear | Allonge, lignes, distance | C1 Phalange (Phalanx) : tenir la ligne, punir qui approche | C2 Javelinier (Javelineer) : lancer, distance, cibles volantes |

Passerelles (Lisière) : AB = Lame + Marteau, BC = Marteau + Lance, CA = Lance + Lame.
Anneau des voies : A1 A2 B1 B2 C1 C2, puis C2 touche A1. A1 (Danse) touche donc C2 (Javelinier), A2 (Parade) touche B1 (Briseur), et B2 (Gardien) touche C1 (Phalange).

**Racine : Flux de formes / Form Flow** (talent, niveau 2, 1 PP). Quand ta 2e attaque du tour utilise une forme
différente de la 1re, elle fait +1 dégât. *When your 2nd attack in a turn uses a different form from the 1st, it deals +1 damage.*

## 2. Les 28 nœuds

« Sonné » : la créature perd son prochain déplacement (même effet que le Marteau de base).
Prérequis : nœud du palier précédent dans la voie ou dans une voie voisine (voir §6, question 1).

### Racine et Lisière (1 PP)

| id | Voie | Type | Nom FR / EN | Effet FR | Effet EN | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| lamesort-racine | — | Talent | Flux de formes / Form Flow | Quand ta 2e attaque du tour utilise une forme différente de la 1re, elle fait +1 dégât. | When your 2nd attack in a turn uses a different form from the 1st, it deals +1 damage. | 1 | — |
| lamesort-lis-a | A | Nouveau sort | Lames jumelles / Twin Blades | Sort « plus tard » de la bible (2 Éclats) : 2 attaques d8, sur 1 ou 2 cibles adjacentes. | Bible "later" spell (2 Shards): 2 d8 attacks, on 1 or 2 adjacent targets. | 1 | Racine |
| lamesort-lis-ab | AB | Passif | Enclume et fil / Anvil and Edge | Une créature sonnée par ton Marteau donne +2 pour toucher à ta Lame et à tes Lames jumelles jusqu'à la fin de ton tour. | A creature dazed by your Hammer gives +2 to hit with your Blade and Twin Blades until the end of your turn. | 1 | Lames jumelles ou Impact |
| lamesort-lis-b | B | Amélioration | Impact / Impact | Marteau amélioré : si la cible repoussée heurte un obstacle ou une créature, elle subit 1d4 de plus, et la créature heurtée aussi. | Upgraded Hammer: if the pushed target hits an obstacle or a creature, it takes 1d4 more, and so does the creature it hits. | 1 | Racine |
| lamesort-lis-bc | BC | Amélioration | Coup de hampe / Haft Strike | Lance améliorée : la créature touchée la plus proche est repoussée d'1 case. | Upgraded Spear: the nearest creature hit is pushed back 1 square. | 1 | Impact ou Javelot de lumière |
| lamesort-lis-c | C | Nouveau sort | Javelot de lumière / Light Javelin | Nouveau sort (1 Éclat) : la lance est lancée, d6 à une cible jusqu'à 4 cases. | New spell (1 Shard): the spear is thrown, d6 to one target up to 4 squares away. | 1 | Racine |
| lamesort-lis-ca | CA | Passif | Fente / Lunge | Si tu as utilisé la Lance ou le Javelot ce tour, ta prochaine Lame te fait avancer d'1 case gratuite avant de frapper. | If you used the Spear or the Javelin this turn, your next Blade lets you step 1 free square before striking. | 1 | Javelot de lumière ou Lames jumelles |

### Pénombre (1,5 PP)

| id | Voie | Type | Nom FR / EN | Effet FR | Effet EN | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| lamesort-pen-a1 | A1 Danse | Exploration | Trancheur de lianes / Vine Cutter | +2 aux tests pour franchir la végétation (lianes, ronces). 1 fois par mission, tu tranches les Racines de la Brume : la sortie fermée se rouvre aussitôt. | +2 to tests to get through vegetation (vines, brambles). Once per mission, you cut the Mist's Roots: the closed exit reopens at once. | 1,5 | Lames jumelles ou Fente |
| lamesort-pen-a2 | A2 Parade | Passif | Contre-lame / Counter-blade | Quand une créature adjacente te rate au corps à corps, elle subit 1d4. | When an adjacent creature misses you in melee, it takes 1d4. | 1,5 | Lames jumelles ou Enclume et fil |
| lamesort-pen-b1 | B1 Briseur | Exploration | Brise-roc / Rockbreaker | +2 aux tests de force (forcer une porte, un coffre coincé, désamorcer en cassant). 1 fois par mission, tu détruis un obstacle (rocher, souche) pour ouvrir un passage. | +2 to strength tests (force a door or a stuck chest, disarm by smashing). Once per mission, you destroy an obstacle (rock, stump) to open a way. | 1,5 | Impact ou Enclume et fil |
| lamesort-pen-b2 | B2 Gardien | Nouveau sort | Cercle du marteau / Hammer Circle | Nouveau sort (1 Éclat) : d4 à toutes les créatures adjacentes, repoussées d'1 case. | New spell (1 Shard): d4 to every adjacent creature, pushed back 1 square. | 1,5 | Impact ou Coup de hampe |
| lamesort-pen-c1 | C1 Phalange | Passif | Garde de pointe / Point Guard | 1 fois par round, quand une créature arrive à côté de toi, elle subit 1d4. | Once per round, when a creature moves next to you, it takes 1d4. | 1,5 | Javelot de lumière ou Coup de hampe |
| lamesort-pen-c2 | C2 Javelinier | Exploration | Sonde de lumière / Light Probe | Tu fouilles un point de fouille jusqu'à 2 cases (ta propre tentative), et +2 pour désamorcer un piège à distance en le déclenchant avec la lance. | You search a search spot up to 2 squares away (your own attempt), and +2 to disarm a trap from a distance by triggering it with the spear. | 1,5 | Javelot de lumière ou Fente |

### Profondeurs (2 PP)

| id | Voie | Type | Nom FR / EN | Effet FR | Effet EN | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| lamesort-pro-a1 | A1 Danse | Amélioration | Ballet des lames / Blade Ballet | Lames jumelles améliorées : entre les 2 attaques, tu peux te déplacer jusqu'à 2 cases (les cibles n'ont plus besoin d'être côte à côte). | Upgraded Twin Blades: between the 2 attacks, you may move up to 2 squares (the targets no longer need to be side by side). | 2 | Pénombre A1, A2 ou C2 ; demande Lames jumelles |
| lamesort-pro-a2 | A2 Parade | Nouveau sort | Lame-bouclier / Shield Blade | Nouveau sort (1 Éclat, auto) : jusqu'à ton prochain tour, la 1re attaque qui touche toi ou un allié adjacent est parée (aucun dégât). | New spell (1 Shard, auto): until your next turn, the 1st attack that hits you or an adjacent ally is parried (no damage). | 2 | Pénombre A2, A1 ou B1 |
| lamesort-pro-b1 | B1 Briseur | Amélioration | Fracas / Shatter | Marteau amélioré : la cible touchée perd 1 Défense jusqu'à la fin du combat (−2 au plus). | Upgraded Hammer: the target hit loses 1 Defense until the end of the fight (−2 at most). | 2 | Pénombre B1, A2 ou B2 |
| lamesort-pro-b2 | B2 Gardien | Passif | Interposition / Interpose | 1 fois par round, quand un allié adjacent est attaqué, tu échanges de place avec lui avant le jet : tu deviens la cible. | Once per round, when an adjacent ally is attacked, you swap places with them before the roll: you become the target. | 2 | Pénombre B2, B1 ou C1 |
| lamesort-pro-c1 | C1 Phalange | Passif | Tenir la ligne / Hold the Line | Une créature qui arrive à 2 cases ou moins de toi en ligne droite doit s'arrêter là (sauf les volants et le boss). | A creature that comes within 2 squares of you in a straight line must stop there (except flyers and the boss). | 2 | Pénombre C1, B2 ou C2 |
| lamesort-pro-c2 | C2 Javelinier | Nouveau sort | Pluie de javelots / Javelin Rain | Nouveau sort (2 Éclats) : d6 à 3 créatures différentes au plus, jusqu'à 4 cases. | New spell (2 Shards): d6 to up to 3 different creatures, up to 4 squares away. | 2 | Pénombre C2, C1 ou A1 |

### Cœur du Voile (2,5 PP)

| id | Voie | Type | Nom FR / EN | Effet FR | Effet EN | PP | Prérequis |
|---|---|---|---|---|---|---|---|
| lamesort-coe-a1 | A1 Danse | Nouveau sort | Lames d'orage / Storm Blades | Nouveau sort (2 Éclats) : tu te déplaces jusqu'à 3 cases et frappes d8 chaque créature à côté de laquelle tu passes (3 au plus). | New spell (2 Shards): you move up to 3 squares and strike d8 at each creature you pass next to (3 at most). | 2,5 | Profondeurs A1, A2 ou C2 |
| lamesort-coe-a2 | A2 Parade | Amélioration | Riposte affilée / Honed Riposte | Contre-lame renforcée : 1d8 au lieu de 1d4, et la créature est sonnée. | Stronger Counter-blade: 1d8 instead of 1d4, and the creature is dazed. | 2,5 | Profondeurs A2, A1 ou B1 ; demande Contre-lame |
| lamesort-coe-b1 | B1 Briseur | Nouveau sort | Séisme / Quake | Nouveau sort (2 Éclats) : d6 à toutes les créatures à 2 cases ou moins ; elles perdent leur prochain déplacement. | New spell (2 Shards): d6 to every creature within 2 squares; they lose their next move. | 2,5 | Profondeurs B1, A2 ou B2 |
| lamesort-coe-b2 | B2 Gardien | Passif | Dernier rempart / Last Stand | 1 fois par combat, quand un allié à 2 cases ou moins tomberait à 0 PV, il reste à 1 PV et tu subis les dégâts en trop. | Once per fight, when an ally within 2 squares would drop to 0 HP, they stay at 1 HP and you take the excess damage. | 2,5 | Profondeurs B2, B1 ou C1 |
| lamesort-coe-c1 | C1 Phalange | Amélioration | Hérisson de lumière / Light Hedgehog | Garde de pointe renforcée : plus de limite par round, et 1d6 au lieu de 1d4. | Stronger Point Guard: no longer limited per round, and 1d6 instead of 1d4. | 2,5 | Profondeurs C1, B2 ou C2 ; demande Garde de pointe |
| lamesort-coe-c2 | C2 Javelinier | Amélioration | Javelot perçant / Piercing Javelin | Javelot amélioré : portée 5, il touche aussi la créature juste derrière la cible, et +2 pour toucher les volants. | Upgraded Javelin: range 5, it also hits the creature right behind the target, and +2 to hit flyers. | 2,5 | Profondeurs C2, C1 ou A1 ; demande Javelot de lumière |

### Pouvoirs (5 PP, 1 fois par combat, 5 Éclats, un seul par héros)

| id | Branche | Nom FR / EN | Effet FR | Effet EN | PP | Prérequis |
|---|---|---|---|---|---|---|
| lamesort-pou-a | Lame | Mille lames / Thousand Blades | 💎 5, 1 action : 6 attaques d8 réparties comme tu veux sur les créatures à 2 cases ou moins ; tu peux te déplacer de 2 cases entre deux attaques. | 💎 5, 1 action: 6 d8 attacks split as you like among creatures within 2 squares; you may move 2 squares between two attacks. | 5 | Niveau 18, 5 nœuds Lame (AB et CA comprises) |
| lamesort-pou-b | Marteau | Marteau du Voile / Hammer of the Veil | 💎 5, 1 action : 2d12 à une cible et d8 à toutes les autres créatures à 2 cases ; toutes sont repoussées de 2 cases et sonnées. | 💎 5, 1 action: 2d12 to one target and d8 to every other creature within 2 squares; all are pushed back 2 squares and dazed. | 5 | Niveau 18, 5 nœuds Marteau (AB et BC comprises) |
| lamesort-pou-c | Lance | Lance céleste / Celestial Spear | 💎 5, 1 action : une lance de lumière traverse toute la tuile en ligne droite ; 2d10 à toutes les créatures sur la ligne, touche automatique. | 💎 5, 1 action: a spear of light crosses the whole tile in a straight line; 2d10 to every creature on the line, automatic hit. | 5 | Niveau 18, 5 nœuds Lance (BC et CA comprises) |

**Aptitudes d'exploration** : Lame → Trancheur de lianes, Marteau → Brise-roc, Lance → Sonde de lumière (toutes en Pénombre).

**Sorts appris dans l'arbre** :

- 1 sort « plus tard » déjà dans la bible : Lames jumelles ;
- 6 sorts nouveaux : Javelot de lumière, Cercle du marteau, Lame-bouclier, Pluie de javelots, Lames d'orage, Séisme.

Avec les 3 sorts de départ, un Lamesort de niveau 20 connaît 10 sorts au plus, et 8 ou 9 avec les arbres types
(9 pour le spécialisé, 8 pour le mélangé). C'est dans la fourchette du cadre (8 à 10).

## 3. Budget

| Palier | Nœuds | Somme PP | Moyenne | Cible | Écart |
|---|---|---|---|---|---|
| Racine | 1 | 1 | 1 | 1 | 0 % |
| Lisière | 6 | 6 | 1 | 1 | 0 % |
| Pénombre | 6 | 9 | 1,5 | 1,5 | 0 % |
| Profondeurs | 6 | 12 | 2 | 2 | 0 % |
| Cœur du Voile | 6 | 15 | 2,5 | 2,5 | 0 % |
| Pouvoirs | 3 | 15 | 5 | 5 | 0 % |
| **Total** | **28** | **58** | | | |

Les PP sont des estimations de conception, faites avec la grille du cadre. Nœuds à surveiller en simulation :

- **Tenir la ligne** et **Dernier rempart** : effets de contrôle ou de survie, difficiles à chiffrer en PP. Ils risquent d'être au-dessus de 2 / 2,5 PP.
- **Lames d'orage** et **Séisme** : zones à 2 Éclats. Leur valeur dépend beaucoup du nombre de créatures.
- **Flux de formes** : +1 dégât, mais seulement si l'on change de forme. Au niveau 2, le Lamesort n'a que 2 actions, et l'une sert souvent à se déplacer : la racine peut valoir moins de 1 PP.

## 3 bis. Coûts en Éclats (règle commune du 30/11/2026)

La règle est dans le cadre commun (§4, « Coût des sorts en Éclats ») : des coûts de 1 à 6 Éclats, avec un plafond par palier
pour un nouveau sort (Lisière 2, Pénombre 3, Profondeurs 4, Cœur 5). Une amélioration coûte au plus 1 Éclat de plus que
la version d'avant. Les pouvoirs coûtent 5 Éclats pour le Lamesort, soit environ les deux tiers de sa réserve au niveau 18 (8),
et ils ont été renforcés d'environ moitié. Le champ `cout` est écrit dans la bible sur chaque nœud concerné.

| Nœud | 💎 | | Nœud | 💎 |
|---|---|---|---|---|
| Lames jumelles (lis-a) | 2 | | Lame-bouclier (pro-a2) | 1 |
| Impact (lis-b), Marteau amélioré | 1 | | Fracas (pro-b1), Marteau amélioré | 1 |
| Coup de hampe (lis-bc), Lance améliorée | 1 | | Pluie de javelots (pro-c2) | 2 |
| Javelot de lumière (lis-c) | 1 | | Lames d'orage (coe-a1) | 2 |
| Cercle du marteau (pen-b2) | 1 | | Séisme (coe-b1) | 2 |
| Ballet des lames (pro-a1), Lames jumelles améliorées | 2 | | Javelot perçant (coe-c2), Javelot amélioré | 1 |
| Mille lames, Marteau du Voile, Lance céleste (pouvoirs) | 5 | | | |

Tous les coûts restent sous les plafonds. Les effets des sorts n'ont pas changé, et le budget en PP non plus.
Seuls les pouvoirs sont passés de « gratuits » à 5 Éclats, avec un effet renforcé.

## 4. Arbres types pour les simulations

Un nœud par niveau, du niveau 2 au niveau 20 (19 points). Points bonus non comptés. L'accès est vérifié au moment de chaque achat.

### Spécialisé : Danseur de lames (branche Lame, pouvoir Mille lames)

| Niv. | Nœud | | Niv. | Nœud |
|---|---|---|---|---|
| 2 | Flux de formes | | 12 | Ballet des lames (Prof. A1) |
| 3 | Lames jumelles (A) | | 13 | Lame-bouclier (Prof. A2) |
| 4 | Fente (CA) | | 14 | Fracas (Prof. B1) |
| 5 | Enclume et fil (AB) | | 15 | Pluie de javelots (Prof. C2) |
| 6 | Trancheur de lianes (Pén. A1) | | 16 | Lames d'orage (Cœur A1) |
| 7 | Contre-lame (Pén. A2) | | 17 | Riposte affilée (Cœur A2) |
| 8 | Impact (B) | | 18 | **Mille lames** (pouvoir A) |
| 9 | Javelot de lumière (C) | | 19 | Cercle du marteau (Pén. B2) |
| 10 | Brise-roc (Pén. B1) | | 20 | Javelot perçant (Cœur C2) |
| 11 | Sonde de lumière (Pén. C2) | | | |

Aux niveaux simulés :

- niveau 5 : racine, Lames jumelles, Fente, Enclume et fil ;
- niveau 10 : en plus Trancheur, Contre-lame, Impact, Javelot, Brise-roc ;
- niveau 15 : en plus Sonde, Ballet, Lame-bouclier, Fracas, Pluie de javelots ;
- niveau 20 : tout le tableau.

Branche Lame au niveau 18 : 8 nœuds.

### Mélangé : Gardien-phalange (Marteau Gardien et Lance Phalange, pouvoir Marteau du Voile)

| Niv. | Nœud | | Niv. | Nœud |
|---|---|---|---|---|
| 2 | Flux de formes | | 12 | Interposition (Prof. B2) |
| 3 | Impact (B) | | 13 | Tenir la ligne (Prof. C1) |
| 4 | Coup de hampe (BC) | | 14 | Fracas (Prof. B1) |
| 5 | Javelot de lumière (C) | | 15 | Pluie de javelots (Prof. C2) |
| 6 | Cercle du marteau (Pén. B2) | | 16 | Dernier rempart (Cœur B2) |
| 7 | Garde de pointe (Pén. C1) | | 17 | Séisme (Cœur B1) |
| 8 | Lames jumelles (A) | | 18 | **Marteau du Voile** (pouvoir B) |
| 9 | Enclume et fil (AB) | | 19 | Hérisson de lumière (Cœur C1) |
| 10 | Brise-roc (Pén. B1) | | 20 | Contre-lame (Pén. A2) |
| 11 | Sonde de lumière (Pén. C2) | | | |

Branche Marteau au niveau 18 : 8 nœuds (B, AB, BC, Pén. B1 et B2, Prof. B1 et B2, Cœur B1 et B2).

## 5. La maquette

[lamesort.html](lamesort.html) est une page autonome. Elle montre :

- l'éventail complet : racine, Lisière avec ses passerelles, 6 voies sur 3 paliers et 3 pouvoirs ;
- les liens d'accès ;
- une couleur par branche (Lame bleu, Marteau ambre, Lance violet ; les passerelles en dégradé) ;
- un bouton FR/EN ;
- le détail d'un nœud au clic ;
- le tableau de budget ;
- un sélecteur qui surligne un arbre type, avec le niveau d'achat de chaque nœud.

## 6. Questions ouvertes

1. **Lecture de l'accès** (cadre §2). « Un nœud de sa voie ou de la voie voisine reliée par un trait » : j'ai relié chaque voie à ses
   **deux** voisines de l'anneau (A1 ↔ C2 et A2, etc.), en plus de sa propre voie. Si le cadre ne vise qu'une voisine, il faut le préciser
   pour les 6 classes. Cela changerait les prérequis des Profondeurs et du Cœur.
2. **Améliorations d'un nœud non pris**. Ballet des lames, Riposte affilée, Hérisson de lumière et Javelot perçant améliorent un sort ou un
   passif appris dans l'arbre. Je leur ai ajouté « demande [le nœud de base] ». Le cadre ne prévoit pas ce cas : faut-il une règle commune ?
3. **Réactions**. Contre-lame, Garde de pointe, Interposition, Tenir la ligne et Dernier rempart agissent pendant le tour de la Brume.
   La mission 1 n'en a qu'une seule, la Riposte du Rempart. L'appli devra les gérer, et il faudra garder à table un rappel par réaction.
4. **Exploration tardive**. Les 3 aptitudes d'exploration sont en Pénombre (niveau 6 et plus) : la Lisière est consacrée au combat.
   Cela suffit pour la règle « au moins 1 par branche ». À revoir si l'on veut une aptitude dès la Lisière.
5. **Mot « sonné »**. Je l'utilise pour « la créature perd son prochain déplacement », l'effet du Marteau. Il faudrait le fixer
   dans les règles communes, pour que les autres classes l'emploient aussi.
6. **Coût des pouvoirs pour le Lamesort**. Toutes ses attaques coûtent au moins 1 Éclat, et sa réserve est petite (8 au niveau 18).
   Mille lames coûte 5 Éclats pour 6 attaques d8, soit à peine plus que 5 Lames (5 d8) pour le même prix : son vrai gain est
   de tout faire en 1 action. Il faudra vérifier en simulation qu'un pouvoir à 5 Éclats ne vide pas le Lamesort pour la fin du
   combat. Si c'est le cas, il faudra soit un pouvoir à 4 Éclats, soit 7 attaques.
