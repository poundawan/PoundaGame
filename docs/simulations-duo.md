# Simulations du jeu à deux — mission 1 (v1 à v6, 2026-12-08)

> **La v6 (§11) est le réglage actuel du jeu.** Les versions précédentes restent pour mémoire. Les versions précédentes restent pour mémoire.

> Script : [`tools/simulation/duo.js`](../tools/simulation/duo.js) (résultats bruts : `duo_resultats.json`).
> Règles testées : celles de [duo.md](duo.md), codées dans `jeu/index.html`.
> Relancer : `node tools/simulation/duo.js 500` (500 parties par paire et par chemin, environ 30 s).

## 1. Méthode

- **Les 15 paires de classes**, deux héros de classes différentes.
- **Race et familier** tirés au hasard, toujours différents entre les deux héros. Races : Humains,
  Marqués, Mah, Astréens.
- **Les deux chemins** (raccourci par la saulaie, détour par la champignonnière) à parts égales.
- **500 parties** par paire et par chemin, soit 15 000 par réglage. Marge d'erreur : environ ±1 point
  sur le total, ±3 points par paire.
- La Brume est jouée par l'appli. Les héros suivent l'IA de la simulation, pas un vrai joueur.

## 2. Ce qui a été codé

| Règle | Dans la simulation |
|---|---|
| **Relever** | 2 actions sur une case voisine, le héros revient à la moitié de ses PV. Une fois par combat et par héros. Hors combat, le partenaire relève sans coût. |
| **Ensemble** | +2 pour toucher une créature que l'autre héros a déjà attaquée ce round. |
| **Familier équipier** | Sa propre case, **6 PV** (4 + 2 au Lien 1), Défense 1. Il bloque les créatures. Il se place à côté de son héros, du côté des créatures. À 0 PV, il est épuisé jusqu'au prochain repos. Si son héros est à terre, il fait sa mission seul. |
| **Cible des créatures** | Elles visent les héros ; un familier seulement s'il est **2 cases plus près** qu'un héros. |
| **Curiosités ouvertes** | Tout héros peut étudier une Curiosité (Instinct −3, une tentative par exploration). Le Marqué réussit sans test et choisit entre 2 révélations. |
| **Signes de la borne** | 2 tentatives par héros. |
| **Brume** | 4 points d'invocation par combat (au lieu de 5). |
| **Compensation à 2 héros** | +3 PV par héros (gardé) ; **le +1 aux dégâts est supprimé**. |

## 3. Résultats

### Effet de chaque règle (150 parties par paire et par chemin)

| Réglage | Victoire | Raccourci | Détour | Héros à terre à la fin |
|---|---|---|---|---|
| Avant le jeu à deux | 84 % | 82 % | 85 % | 19 % |
| + Relever | 88 % | 83 % | 93 % | 10 % |
| + Ensemble | 91 % | 87 % | 94 % | 9 % |
| + Familiers équipiers | 93 % | 88 % | 99 % | 1 % |
| + Curiosités ouvertes, Brume à 4 | 93 % | 88 % | 99 % | 1 % |
| **Réglage proposé** (sans le +1 aux dégâts, créatures visant les héros) | **85 %** | **76 %** | **94 %** | **2 %** |

Les nouvelles règles aident beaucoup : **+9 points** en tout. Supprimer le bonus de +1 aux dégâts
ramène la mission au niveau voulu.

### Réglage proposé (500 parties par paire et par chemin)

| Paire | Victoire | | Paire | Victoire |
|---|---|---|---|---|
| Rempart + Tisseur | **63 %** | | Lamesort + Passe-Ombre | 89 % |
| Rempart + Passe-Ombre | **70 %** | | Pisteur + Passe-Ombre | 89 % |
| Rempart + Lamesort | 73 % | | Élémentaliste + Passe-Ombre | 91 % |
| Rempart + Élémentaliste | 73 % | | Tisseur + Pisteur | 95 % |
| Tisseur + Passe-Ombre | 79 % | | Lamesort + Pisteur | 96 % |
| Rempart + Pisteur | 84 % | | Pisteur + Élémentaliste | 96 % |
| Tisseur + Lamesort | 86 % | | Tisseur + Élémentaliste | 97 % |
| | | | Lamesort + Élémentaliste | 97 % |

- **Par classe** : Rempart 73 %, Passe-Ombre 83 %, Tisseur 84 %, Lamesort 88 %, Élémentaliste 91 %, Pisteur 92 %.
- **Par race** : de 83 % (Astréens) à 87 % (Mah). Écart faible.
- **Par familier** : de 82 % (Loir) à 88 % (Hermine). Écart faible.
- **Échecs** : 14 % par la lanterne, 1 % parce que les deux héros sont à terre.
- **Rapport de reconnaissance** : 3,5 informations sur 4 en moyenne (3,3 avant).

## 4. Ce qu'on apprend

1. **Le combat ne fait presque plus peur.** Avec les familiers sur le plateau, les héros sont rarement
   menacés : le PV le plus bas atteint par un héros est en moyenne de 50 % (30 % avant), et un héros ne
   passe sous 25 % de ses PV que dans 18 % des parties (48 % avant). Les familiers bloquent le passage
   et encaissent : ils sont épuisés 1,4 fois par partie. La règle pour relever ne sert presque jamais.
   **Toute la difficulté vient de la lanterne.** C'est à corriger : le jeu promet aussi de la tension
   en combat.
2. **Le Rempart reste la classe la plus faible**, et de loin : ses 5 paires sont les 5 plus basses
   sauf une. Rempart + Tisseur (63 %) est sous l'objectif de 70 %. C'est le premier chantier
   d'autonomie (duo.md §4) : il manque de dégâts, et son rôle de protecteur fait doublon avec les familiers.
3. **Le Tisseur dépend de son partenaire** : 97 % avec l'Élémentaliste, 63 % avec le Rempart.
4. **Le raccourci est bien plus dur que le détour** (76 % contre 94 %), parce qu'il traverse la brume
   et coûte plus de charges. Les deux chemins sont censés se valoir.
5. **Races et familiers sont équilibrés entre eux** à ce niveau : aucun ne fait gagner ou perdre plus
   de 3 points. Rien ne pousse à en retirer pour l'équilibre.

## 5. Pistes pour la prochaine série

- **Rendre le combat menaçant** sans rendre la mission plus dure dans l'ensemble. Par exemple :
  familiers à 4 PV ; créatures qui contournent un familier au lieu de s'arrêter devant ; ou moins de
  charges perdues par round mais créatures plus fortes.
- **Rempart** : tester des sorts de départ plus offensifs (Riposte qui dure tout le round adverse,
  Coup de bouclier d8), puis le **Tisseur** (Lien de vie d8 en attaque).
- **Raccourci** : réduire d'1 charge le coût de la saulaie, ou rendre le détour plus long.
- Ces trois chantiers se règlent ensemble : une fois le combat rendu plus dangereux, il faudra
  revoir le coût en charges pour garder environ 82 % de victoires.

## 6. v2 : combats plus durs, Rempart sac à PV, familiers utiles

Demandes : plus de bonus « à 2 héros » (les +3 PV vont dans les PV de base), des combats plus
compliqués, un Rempart sac à PV, des familiers vraiment utiles.

### Ce qui change par rapport à la v1

| Sujet | v2 |
|---|---|
| PV de base | +3 pour toutes les classes (Tisseur 12, Lamesort 13, Pisteur 12, Élémentaliste 10, Passe-Ombre 12). Plus de bonus « à 2 héros ». |
| Rempart | **24 PV**. **Garde** : une créature à son contact doit l'attaquer. **Riposte passive** : d6 à chaque créature qui l'attaque au contact. |
| Familiers | Mission **gratuite une fois par round**, depuis leur case. Ils **ne bloquent plus** les créatures. Salamandre : Braise d4 à 3 cases ; Hibou : +2 pour toucher une créature à 6 cases. |
| Créatures | +2 en attaque, dégâts d'un cran au-dessus, PV ×1,3. |
| Lumignon | 34 charges au départ (32 avant). |

### Comment on y est arrivé (150 parties par paire et par chemin)

- **Familiers libres seuls** : 95 % de victoires. Ils deviennent très utiles, la mission trop facile.
- **Créatures plus résistantes (PV ×1,4 à ×1,8)** : la mission se durcit, mais seulement par la
  lanterne (les combats durent plus longtemps). Mauvaise piste.
- **Créatures qui frappent plus fort (+2 en attaque, dégâts d'un cran)** et PV ×1,2 à ×1,3 : les héros
  sont vraiment en danger. C'est la bonne piste.
- **Rempart** : passer de 15 à 28 PV ne change presque rien (72 % → 77 %) : un Rempart qui encaisse
  sans faire de dégâts laisse les combats traîner. Ce qui le relève, c'est de **rendre les coups** :
  avec 24 PV et une riposte d6 permanente, il passe à 85-88 %.

### Résultat v2 (500 parties par paire et par chemin, 15 000 parties)

| Mesure | v1 | **v2** |
|---|---|---|
| Victoire | 85 % | **85 %** |
| Raccourci / détour | 76 % / 94 % | **85 % / 85 %** |
| Échecs par la lanterne / par les héros | 14 % / 1 % | **8 % / 7 %** |
| PV le plus bas atteint par un héros (moyenne) | 50 % | **30 %** |
| Parties où un héros passe sous 25 % de ses PV | 18 % | **53 %** |
| Héros encore à terre à la fin | 2 % | 16 % |
| Familiers épuisés par partie | 1,4 | 2,0 |

- **Paires** : de 77 % (Tisseur + Passe-Ombre, Élémentaliste + Passe-Ombre) à 92 % (Rempart + Pisteur).
  Toutes dans la cible de 70 à 90 %, sauf deux un peu au-dessus (91 et 92 %).
- **Classes** : Passe-Ombre 80 %, Élémentaliste 84 %, Lamesort 85 %, Tisseur 86 %, Pisteur 87 %, Rempart 88 %.
- **Races** : 84 à 85 %. Aucune différence.
- **Familiers** : Hérisson 78 %, Hibou 83 %, Salamandre 85 %, Lynx 86 %, Loir 88 %, Hermine 90 %.

### Utilité des familiers

| Réglage v2 | Victoire | Un héros sous 25 % |
|---|---|---|
| Avec familiers (mission gratuite) | 85 % | 53 % |
| Familiers sur le plateau, mission payée par une action du héros | 69 % | 67 % |
| Sans familiers sur le plateau | 45 % | 92 % |

Les familiers valent environ **40 points de victoire** : ils comptent maintenant autant qu'un équipier.

### À suivre

- **Passe-Ombre** (80 %) : la classe la plus basse ; ses paires avec Tisseur et Élémentaliste sont à 77 %.
- **Hérisson** (78 %) contre **Hermine** (90 %) : 12 points d'écart. Le Hérisson est le seul familier
  sans attaque ; sa mission (bloquer une case) ou son atout est à revoir.
- **Rempart** : il lui faut un 3e sort de départ, puisque Riposte devient passive ; son arbre est à
  réécrire (branche Riposte).
- Les créatures modifiées (+2 en attaque, dégâts, PV ×1,3) sont à reporter dans le bestiaire.

## 7. v3 : créatures qui visent le plus proche, tous les familiers attaquent

Demandes : les créatures n'attaquent plus le Rempart d'office, elles visent **la cible la plus proche**
(héros ou familier) ; c'est le sort **Défi** de son arbre qui les force à l'affronter. **Tous les
familiers ont une attaque.**

| Sujet | v3 |
|---|---|
| Rempart | 24 PV, Riposte passive d6. **Plus de Garde.** |
| Cible des créatures | La plus proche, héros ou familier, puis la plus blessée. |
| Familiers | Chacun a une **attaque** : Braise d4 (3 cases), Serres d4 (6 cases, marque), Bond d4 (attire), Morsure d6, Piquants d4 (3 cases), Coup de queue d4. À chaque round, sans action : l'attaque ou la mission spéciale. |
| Créatures | PV ×1,4 (au lieu de ×1,3), le reste comme en v2. |

Étapes (150 parties par paire et par chemin) : retirer la Garde et donner une attaque à tous les
familiers fait passer la mission de 86 % à 87 % ; le Rempart reste à 87 %, la Garde n'était donc pas
nécessaire. Le Hérisson restait à 80 % avec des piquants au contact seulement : à 3 cases, il passe à 85 %.
Les PV des créatures à ×1,4 ramènent la mission à 82 %.

### Résultat v3 (500 parties par paire et par chemin, 15 000 parties)

| Mesure | v2 | **v3** |
|---|---|---|
| Victoire | 85 % | **82 %** |
| Raccourci / détour | 85 % / 85 % | **82 % / 82 %** |
| Échecs par la lanterne / par les héros | 8 % / 7 % | **10 % / 8 %** |
| Parties où un héros passe sous 25 % de ses PV | 53 % | 50 % |
| Héros encore à terre à la fin | 16 % | 19 % |
| Familiers épuisés par partie | 2,0 | 2,6 |

- **Paires** : de 75 % (Tisseur + Passe-Ombre, Élémentaliste + Passe-Ombre) à 92 % (Tisseur + Pisteur).
  Toutes dans la cible de 70 à 90 %, sauf Tisseur + Pisteur (92 %).
- **Classes** : Passe-Ombre 77 %, Rempart 81 %, Élémentaliste 82 %, Lamesort 83 %, Tisseur 84 %, Pisteur 86 %.
- **Races** : 81 à 83 %.
- **Familiers** : Hérisson 79 %, Lynx 80 %, Salamandre 82 %, Hibou 83 %, Loir 84 %, Hermine 86 %.

### À suivre

- **Passe-Ombre** (77 %) : la classe la plus basse, dans les 6 paires les plus faibles.
- **Défi** n'est pas simulé : la simulation joue des héros de niveau 1. Il faudra le tester avec les
  niveaux 2 et plus.
- **Rempart** : 3e sort de départ à trouver (Riposte est passive), branche Riposte de l'arbre à réécrire.
- Reporter les créatures modifiées dans le bestiaire.

## 8. v4 : le Rempart ne renvoie plus les dégâts automatiquement

Demande : pas de riposte automatique ; on garde la Riposte comme sort et la branche Riposte de l'arbre ;
on peut augmenter un peu ses dégâts.

| Réglage du Rempart (150 parties par paire et par chemin) | Rempart | Mission |
|---|---|---|
| Sans riposte passive (Riposte = sort d4, 1 Éclat) | 67 % | 78 % |
| + Coup de bouclier d8 | 72 % | 79 % |
| + Coup de bouclier d10 | 80 % | 81 % |
| + Coup de bouclier d8 et Riposte d6 | 76 % | 80 % |
| **+ Coup de bouclier d8 et Maîtrise 11** (retenu) | **80 %** | **82 %** |

Retenu : le plus petit changement qui suffit, **Coup de bouclier d8 et Maîtrise 11** (24 PV, Défense 3).

### Résultat v4 (500 parties par paire et par chemin, 15 000 parties)

- **Victoire 81 %** (raccourci 80 %, détour 83 %). Échecs : lanterne 11 %, héros 8 %. Un héros passe
  sous 25 % de ses PV dans 48 % des parties.
- **Paires** : de 76 % (Tisseur + Passe-Ombre, Élémentaliste + Passe-Ombre) à 90 % (Tisseur + Pisteur,
  Lamesort + Pisteur). Toutes dans la cible de 70 à 90 %.
- **Classes** : Passe-Ombre 77 %, Rempart 80 %, Élémentaliste 81 %, Tisseur 82 %, Lamesort 82 %, Pisteur 85 %.
- **Races** : 80 à 82 %. **Familiers** : de 79 % (Hérisson) à 85 % (Hermine).

### À suivre

- **Passe-Ombre** (77 %) reste la classe la plus basse.
- **Défi** à simuler avec des héros de niveau 2 et plus.
- Reporter dans le bestiaire et dans la fiche du Rempart les valeurs modifiées.

## 9. Le Passe-Ombre joue-t-il ses sorts de placement ?

Le Passe-Ombre (77 %) est la classe la plus basse. Jusqu'ici, l'IA ne lançait jamais **Pas d'ombre**
(téléportation à 4 cases) ni **Échange d'ombres** (échange de place) : il ne jouait que **Lame d'ombre**
(d6 à 2 cases), sa seule attaque. On a appris à l'IA trois usages :

1. **Échange pour sauver** : si le partenaire est sous 40 % de ses PV et au contact d'une créature, et
   que le Passe-Ombre est en meilleure santé, il prend sa place.
2. **Fuite** : entouré de 2 créatures, ou blessé au contact, il se téléporte à 2 cases des créatures
   (bonne portée pour Lame d'ombre), sans créature à son contact.
3. **Approche** : si aucune créature n'est à 2 cases et que la marche ne suffit pas, il se téléporte
   à 2 cases de la créature la plus faible.

| IA du Passe-Ombre (300 à 500 parties par paire et par chemin) | Passe-Ombre | Mission |
|---|---|---|
| Sans placement (avant) | 77 % | 81 % |
| Les trois usages | **74 %** | 80 % |
| Échange seul | 75 % | 81 % |
| Fuite seule | **73 %** | 81 % |
| Approche seule (gardée dans l'IA) | **78 %** | 82 % |

Usages par partie avec les trois : 0,3 échange, 0,8 fuite, 0,6 approche.

**Conclusion : le problème vient de la conception, pas seulement de la simulation.** Ses sorts de placement
coûtent une action et un Éclat sans faire de dégâts :

- **fuir** ne sert presque à rien : les créatures le rattrapent au round suivant (3 à 5 cases de
  déplacement), et il a perdu une attaque ;
- **échanger** sauve le partenaire, mais met le Passe-Ombre (12 PV, Défense 2) au contact à sa place ;
- seule **l'approche** aide un peu, sur les tuiles pleines de rochers.

L'IA garde l'approche seule. Il faut maintenant renforcer la classe elle-même (étape 2).

## 10. v5 : Passe-Ombre, déplacements gratuits et Lame d'ombre d8

Le Passe-Ombre ne regagne qu'1 Éclat par tour et tous ses sorts coûtaient 1 Éclat : chaque Pas d'ombre
ou Échange lui coûtait **son attaque du tour**. Décision : ces deux sorts sont des **déplacements**,
payés par l'action de déplacement, **sans Éclat**, un seul par tour.

| Passe-Ombre (300 parties par paire et par chemin) | Passe-Ombre | Mission |
|---|---|---|
| Sorts de déplacement à 1 Éclat | 78 % | 82 % |
| Sorts de déplacement payés par le déplacement (0 Éclat) | 79 % | 82 % |
| idem, et en plus fuir quand il est entouré | 75 % | 81 % |
| idem, et en plus échanger pour sauver le partenaire | 77 % | 82 % |
| **0 Éclat + Lame d'ombre d8** (retenu) | **85 %** | 85 % |
| 0 Éclat + Lame d'ombre d8, portée 3 | 88 % | 85 % |
| 0 Éclat + Lame d'ombre d8 + Maîtrise 12 | 89 % | 85 % |

La règle des déplacements gratuits est plus juste, mais ne suffit pas : il se tenait déjà à distance en
marchant. Ce qui lui manquait, ce sont les dégâts.

### Résultat v5 (500 parties par paire et par chemin, 15 000 parties)

- **Victoire 84 %** (raccourci 84 %, détour 85 %). Échecs : lanterne 9 %, héros 7 %. Un héros passe
  sous 25 % de ses PV dans 44 % des parties.
- **Paires** : de 76 % (Rempart + Élémentaliste) à 91 % (Tisseur + Pisteur).
- **Classes** : Rempart 81 %, Lamesort 84 %, Élémentaliste 84 %, Tisseur 85 %, Passe-Ombre 85 %, Pisteur 87 %.
  Les 6 classes tiennent en 6 points.
- **Races** : 83 à 85 %. **Familiers** : de 81 % (Hérisson) à 88 % (Hermine).

### À suivre

- La mission est un peu au-dessus de la cible (84 % pour environ 82 %) : petit réglage commun à faire
  (charges du Lumignon ou PV des créatures).
- Le Rempart redevient la classe la plus basse (81 %), ses paires avec l'Élémentaliste, le Tisseur et
  le Lamesort sont à 76-78 %.

## 11. v6 : réglage commun de la difficulté

La v5 donnait 84 % pour une cible d'environ 82 %. Le Rempart n'est pas modifié (décision du 2026-12-08).

| Réglage (300 parties par paire et par chemin) | Mission | Classes |
|---|---|---|
| **33 charges au départ** (retenu) | **82 %** | 78 à 85 % |
| 32 charges | 80 % | 75 à 84 % |
| Créatures PV ×1,5 | 78 % | 75 à 79 % |

### Résultat v6 (500 parties par paire et par chemin, 15 000 parties)

- **Victoire 83 %** (raccourci 81 %, détour 85 %). Échecs : lanterne 10 %, héros 7 %. Un héros passe
  sous 25 % de ses PV dans 44 % des parties.
- **Paires** : de 75 % (Rempart + Lamesort) à 90 % (Lamesort + Pisteur), toutes dans la cible.
- **Classes** : Rempart 79 %, Tisseur 83 %, Lamesort 83 %, Élémentaliste 83 %, Passe-Ombre 84 %, Pisteur 86 %.
- **Races** : 82 à 84 %. **Familiers** : de 80 % (Hérisson) à 87 % (Hermine).
