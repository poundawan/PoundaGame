# Le jeu à deux — recentrage (v0.1)

> Décidé le 2026-12-07. Le jeu se recentre sur **2 joueurs en coopération**.
> Ce document fixe les décisions et liste les adaptations. Les chiffres marqués *(à tester)*
> sont des propositions de travail, à confirmer par simulation puis à table.
> Il prime sur les passages de `concept.md`, `brume.md`, `progression.md` et des arbres
> qui supposent un groupe de 3 héros ou plus, jusqu'à ce qu'ils soient réécrits.

## 1. Décisions

| Sujet | Décision |
|---|---|
| Format | **2 héros, coopératif.** C'est le seul format qu'on équilibre. |
| Solo | **Un joueur seul joue les 2 héros.** Pas de règles solo séparées. |
| Brume jouée par un joueur | **Gardée comme variante, plus prioritaire.** La Brume jouée par l'appli devient le mode normal. On n'investit plus dans l'arbre de la Brume tant que le jeu à deux n'est pas réglé. |
| Classes | **Les 6 classes sont gardées et rendues plus autonomes** : chaque paire de classes doit pouvoir réussir une mission. |

## 2. Principe directeur : la paire, pas le groupe

- Chaque héros doit savoir **se défendre, faire des dégâts et se tirer d'affaire seul**, avec un style
  propre. La classe donne une **couleur**, plus un rôle obligatoire.
- La coopération ne vient plus de la répartition des rôles (tank, soin, dégâts) mais des
  **combinaisons entre les deux héros** (§5) et du **familier**, qui fait figure de troisième et
  quatrième membre (§6).
- Les effets qui touchent « les alliés » visent en pratique **un seul partenaire** : un effet
  « tous les alliés » vaut donc beaucoup moins qu'avant, et un effet « soi ou le partenaire » vaut
  le double d'un effet « un allié ».

## 3. Héros à terre : on se relève

À deux, un héros à terre jusqu'à la fin de la mission laisse un joueur sans rien faire et perd
presque la partie. Nouvelle règle *(à tester)* :

- À 0 PV, le héros est **à terre** : il ne joue plus, mais son familier reste sur sa case et peut
  encore agir (mission et atout).
- Son partenaire peut le **relever** : sur une case voisine, **2 actions** (tout son tour). Le héros
  relevé revient à **la moitié de ses PV** (arrondie au-dessus) et joue normalement au tour suivant.
- Un héros relevé est **affaibli** jusqu'au prochain repos : s'il retombe à 0 PV, il ne peut plus être
  relevé pendant ce combat.
- Si **les deux** héros sont à terre, la mission échoue (comme quand le Lumignon s'éteint).
- Le sort Réveil du Tisseur et les soins qui « relèvent » deviennent des façons **moins chères**
  de relever (1 action, à distance).
- Le bonus d'XP de mission n'est plus perdu par un héros relevé ; il l'est par un héros resté à terre
  à la fin de la mission.
- Brume : la récompense **+5 XP par héros à terre** devient **+3 XP par héros mis à terre**
  (une fois par héros et par combat) *(à tester)*.

## 4. Classes plus autonomes

Chaque classe garde sa magie et ses branches ; on ajoute ce qui lui manque pour tenir seule.
Les sorts de départ sont revus en premier, puis les arbres (une conversation par classe, comme pour
la v0.1, avec ce document en entrée).

| Classe | Problème à deux | Direction |
|---|---|---|
| **Rempart** | Provoquer et protéger n'a d'intérêt qu'avec plusieurs alliés ; déjà jugé trop faible ; peu de dégâts. | Recentrer sur « protéger **le** partenaire » (Armure de force, Interposition) et sur l'**encaissement qui rend les coups** : la riposte devient sa vraie source de dégâts dès le niveau 1. Défi (racine) attire les créatures, mais doit aussi rapporter quelque chose (riposte renforcée contre les créatures provoquées). |
| **Tisseur** | Pur soutien : 22 effets d'« allié » dans l'arbre, peu de dégâts. | Le **Lien de vie** qui blesse ou soigne devient son sort d'attaque principal. La branche Entrave doit pouvoir **gagner un combat seule** (immobiliser, affaiblir, drainer). Les liens peuvent se lancer **sur soi**. Les effets de zone sur les alliés deviennent des effets « toi et ton partenaire ». |
| **Lamesort** | Fragile s'il est seul au contact sans tank. | Un peu de survie propre : parade, ou soin léger quand il frappe. |
| **Pisteur** | Peu de soucis : dégâts et contrôle. | Garder ; vérifier qu'il survit quand les créatures arrivent au contact (pièges défensifs, repli). |
| **Élémentaliste** | 7 PV, Défense 0 : ne survit que si l'autre tient la ligne ; déjà trop fort à haut niveau. | Plus de contrôle défensif (givre, mur de pierre) en échange d'un peu de dégâts ; quelques PV de plus au départ. |
| **Passe-Ombre** | Placement, mi-distance : dépend d'un partenaire qui fixe les créatures. | Ses ombres servent aussi à **fuir et esquiver** ; Échange avec le partenaire comme outil central. |

Objectif d'équilibrage : **toutes les paires** (15 paires de classes différentes, 21 si l'on autorise
deux héros de la même classe) entre **70 % et 90 %** de victoires sur la mission 1, sans paire
« obligatoire » *(à tester)*.

## 5. Combinaisons en duo

Ce qui fait l'identité du jeu à deux. Proposition *(à tester)* :

- **Règle commune « Ensemble »** : quand les deux héros attaquent la **même créature** dans le même
  round, la seconde attaque a **+2 pour toucher**.
- **Un nœud de duo par arbre**, à la Lisière (il remplace une passerelle ou une aptitude peu utile
  à deux). Il se déclenche avec **n'importe quelle** classe partenaire. Exemples :
  - Rempart : quand il protège son partenaire, la prochaine attaque du partenaire fait +1 cran de dé ;
  - Élémentaliste : un sort sur une créature que le partenaire a touchée ce round coûte 1 Éclat de moins ;
  - Passe-Ombre : Échange donne aux deux héros une action de déplacement gratuite.
- Le budget de puissance du cadre commun (§4 de `progression.md`) s'applique : un nœud de duo vaut 1 PP.

## 6. Les familiers prennent de la place

Avec 2 héros, il y a 4 figurines sur le plateau : le familier compte autant qu'un équipier.
Pistes *(à tester)* :

- La **mission** du familier reste 1 action, mais il peut agir aussi quand son héros est à terre.
- Le familier peut **occuper une case** pour bloquer un passage (comme le Hérisson aujourd'hui),
  sans pouvoir être attaqué ; ou bien il reçoit quelques PV et peut l'être (à choisir).
- La **Fusion** (Lien 3) devient un moment fort, sans épuiser le familier pour tout le combat.

## 7. Races qui verrouillent du contenu

Avec 2 héros, la plupart des parties n'ont ni Marqué ni Astréen : leur contenu serait souvent perdu.

- **Curiosités du Voile** : tout héros peut les étudier (test d'Instinct Difficile) ; le Marqué réussit
  sans test et choisit parmi 2 révélations.
- **Secrets** : tout héros peut trouver un passage secret en fouillant (test d'Instinct) ; l'Astréen
  le voit sans fouiller et connaît la direction de l'objectif.
- Les tests « une tentative par héros » (signes de la borne) passent à **2 tentatives par héros**,
  ou à une tentative par héros et par repos.

## 8. Équilibrage et rythme

- **Brume** : budget fixé pour 2 héros. On part de **4 points par combat** *(à tester)* ; la question
  du budget selon le nombre d'Explorateurs disparaît.
- **Créatures** : peu de créatures, chacune plus intéressante. Les essaims (5 Chenilles au Chaos de
  pierres) sont réduits ; la table des PV selon le nombre de héros ne garde que la colonne « 2 ».
- **Lumignon** : charges de départ et coût du repos à recalibrer (moins de fouilles en parallèle).
- **XP** : l'XP de mission et le rythme de progression (`progression.md` §3) restent visés par héros ;
  à vérifier avec 2 héros.
- **Simulations** : `sim11` simule des groupes de 4. Une nouvelle simulation joue **toutes les paires**,
  aux niveaux 1, 5, 10, 15 et 20.

## 9. Documents à mettre à jour

- ✅ `concept.md` (format, Brume, questions ouvertes) et `brume.md` (variante).
- ⬜ `scenario/regles-script.md` : passer de « toute combinaison de 2 à 5 Explorateurs » à
  « deux Explorateurs » (« Vous êtes deux »), et autoriser des textes plus proches du binôme.
  À faire dans la conversation « Règles des scripts », seule à modifier ce document.
- ⬜ `scenario/mission1.md` : introduction (« Vous êtes deux ») et rencontres du Chaos de pierres.
- ⬜ `progression.md` : §6 (nouveau héros en cours de campagne : remplacer un héros du duo),
  §7 (la Brume n'est plus prioritaire).
- ⬜ Arbres des 6 classes : autonomie (§4) et nœud de duo (§5).
- ⬜ `jeu/index.html` : relever un héros, règle « Ensemble », races (§7), Brume à 4 points.
  Déjà fait : l'IA peut prendre le détour par la champignonnière à 2 héros, et la partie se lance à
  2 héros par défaut.

## 10. Ordre de travail proposé

1. Héros à terre (§3) et règle « Ensemble » (§5) dans la simulation, puis simulation de toutes les
   paires de la mission 1 au niveau 1 : on voit quelles paires coincent.
2. Sorts de départ plus autonomes pour les classes qui coincent (Rempart, Tisseur, Élémentaliste
   d'abord).
3. Familiers et races (§6, §7).
4. Arbres : une conversation par classe.
5. Textes (règles des scripts, mission 1).
