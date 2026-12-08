# Le jeu à deux — recentrage (v0.1)

> Décidé le 2026-12-07, choix de conception validés le 2026-12-08. Le jeu se recentre sur **2 joueurs en coopération**.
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
| Héros à terre | **Le partenaire le relève** (§3). Validé le 2026-12-08. |
| Coopération | **Simple d'abord** : règle commune « Ensemble » et un nœud de duo par arbre (§5). Validé le 2026-12-08. |
| Familier | **Vrai équipier** : il a ses PV et peut être attaqué (§6). Validé le 2026-12-08. |
| Races | **Curiosités et secrets ouverts à tous** ; Marqués et Astréens le font mieux (§7). Validé le 2026-12-08. |
| Doublons | **Tout unique** : les deux héros ont une classe, une race et un familier différents. Donc **15 paires** de classes à équilibrer. Validé le 2026-12-08. |
| Tuiles | **On garde 8 × 8 cases.** Validé le 2026-12-08. |
| Races du jeu de base | **4 races : Humains, Marqués, Mah, Astréens.** Les **Loutres** et le **peuple-oiseau** sont mis de côté pour une **extension future** (§7 bis). Validé le 2026-12-08. |
| Familiers | Les 6 sont gardés pour l'instant. Ils doivent avoir une **vraie utilité** : mission gratuite à chaque round, ils ne servent plus de murs (§6). Validé le 2026-12-08. |
| PV de base | Les +3 PV accordés à 2 héros **sont intégrés aux PV de base** des classes : il n'y a plus de bonus « à 2 héros ». Validé le 2026-12-08. |
| Combats | **Plus durs** : la défaite doit pouvoir venir des combats, pas seulement de la lanterne (§8). Validé le 2026-12-08. |
| Rempart | **Un sac à PV**, sans riposte automatique, avec un peu plus de dégâts (§4). Les créatures **ne sont pas obligées** de l'attaquer : elles visent la cible la plus proche ; c'est **Défi**, dans son arbre, qui les force à venir l'affronter. Validé le 2026-12-08. |
| Textes | **Écrits pour un binôme** : « Vous êtes deux », choix à deux voix (« l'un de vous… l'autre… »), sans nommer race ni classe (§9). Validé le 2026-12-08. |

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
| **Rempart** | Provoquer et protéger n'a d'intérêt qu'avec plusieurs alliés ; déjà jugé trop faible ; peu de dégâts. | **Sac à PV** (décidé) : **24 PV**. Pas d'attaque forcée de base : c'est le sort **Défi** (racine de l'arbre, niveau 2) qui fait venir les créatures à lui. **Pas de riposte automatique** : Riposte reste un sort (1 Éclat, d4) et la branche Riposte de l'arbre est gardée. **Un peu plus de dégâts** : Coup de bouclier **d8** (au lieu de d6) et Maîtrise **11** (au lieu de 10). |
| **Tisseur** | Pur soutien : 22 effets d'« allié » dans l'arbre, peu de dégâts. | Le **Lien de vie** qui blesse ou soigne devient son sort d'attaque principal. La branche Entrave doit pouvoir **gagner un combat seule** (immobiliser, affaiblir, drainer). Les liens peuvent se lancer **sur soi**. Les effets de zone sur les alliés deviennent des effets « toi et ton partenaire ». |
| **Lamesort** | Fragile s'il est seul au contact sans tank. | Un peu de survie propre : parade, ou soin léger quand il frappe. |
| **Pisteur** | Peu de soucis : dégâts et contrôle. | Garder ; vérifier qu'il survit quand les créatures arrivent au contact (pièges défensifs, repli). |
| **Élémentaliste** | 7 PV, Défense 0 : ne survit que si l'autre tient la ligne ; déjà trop fort à haut niveau. | Plus de contrôle défensif (givre, mur de pierre) en échange d'un peu de dégâts ; quelques PV de plus au départ. |
| **Passe-Ombre** | Placement, mi-distance : une seule petite attaque, et ses sorts de placement lui coûtaient l'Éclat de cette attaque. | **Décidé (2026-12-08)** : **Pas d'ombre** et **Échange d'ombres** sont des déplacements : ils **remplacent sa marche** et ne coûtent **plus d'Éclat** (un seul par tour). **Lame d'ombre passe en d8.** Il passe de 77 % à 85 % de victoires. |

Objectif d'équilibrage : **les 15 paires** de classes (deux héros n'ont jamais la même classe) entre **70 % et 90 %** de victoires sur la mission 1, sans paire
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

Avec 2 héros, il y a 4 figurines sur le plateau. **Décision : le familier est un vrai équipier,
avec une vraie utilité.** Règles de travail (v2, simulées) :

Règles de travail (v3, simulées) :

- Le familier a **sa propre case** et **ses propres PV** : **4 + 2 par niveau de Lien** (6 en Lisière),
  Défense 1. Les créatures peuvent l'attaquer.
- **Il ne bloque pas** : les créatures traversent sa case (sans pouvoir s'y arrêter).
- **À chaque round, sans action de son héros**, il fait **son attaque ou sa mission spéciale**, depuis sa case.
  Il le fait aussi quand son héros est à terre.
- À 0 PV, il est **épuisé** jusqu'au prochain repos. Il ne meurt jamais.
- Les créatures attaquent **la cible la plus proche**, héros ou familier (puis la plus blessée).

**Tous les familiers ont une attaque** (validé le 2026-12-08) :

| Familier | Attaque | Mission spéciale (exploration ou combat) | Atout (1 fois par combat) |
|---|---|---|---|
| Salamandre | **Braise** : d4 à 3 cases | Faufilée : fouille un point de fouille à distance | Éclat aveuglant : créatures à 2 cases −3 à l'attaque ce round |
| Hibou | **Serres** : d4 à 6 cases, et la cible est marquée (+2 pour la toucher ce round) | Vigie : regarde derrière une sortie | Piqué : +2 à la prochaine attaque |
| Lynx | **Bond** : d4 à 4 cases, et la cible doit attaquer le Lynx à son tour | — | Insaisissable : −2 pour être touché |
| Hermine | **Morsure** : **d6** à 4 cases (la plus forte) | — | Morsure : +d4 à la prochaine attaque réussie |
| Hérisson | **Piquants** : d4 à 3 cases | Gardien : bloque une case jusqu'à la fin du round | Boule de piquants : aucun dégât ce round |
| Loir | **Coup de queue** : d4 à 4 cases | Berceuse : endort une créature 1 round (pas le boss) | Rêve partagé : +1 Éclat à lui et un allié |

- Sans familiers, la mission tombe de 82 % à environ 45 % de victoires : ils comptent autant qu'un héros.
- La **Fusion** (Lien 3) devient un moment fort, sans épuiser le familier pour tout le combat.
- À revoir avec ce changement : le Lynx (Bond, Insaisissable) et le Hérisson (Gardien) jouent déjà
  le rôle d'équipier ; leurs missions seront peut-être à différencier.

## 7. Races qui verrouillent du contenu

Avec 2 héros, la plupart des parties n'ont ni Marqué ni Astréen : leur contenu serait souvent perdu.

- **Curiosités du Voile** : tout héros peut les étudier (test d'Instinct Difficile) ; le Marqué réussit
  sans test et choisit parmi 2 révélations.
- **Secrets** : tout héros peut trouver un passage secret en fouillant (test d'Instinct) ; l'Astréen
  le voit sans fouiller et connaît la direction de l'objectif.
- Les tests « une tentative par héros » (signes de la borne) passent à **2 tentatives par héros**,
  ou à une tentative par héros et par repos.

## 7 bis. Races mises de côté

- **Loutres** (Fouineuses) et **peuple-oiseau** (Vol plané) quittent le jeu de base et sont gardés pour
  une **extension future**. Ils ne sont plus mentionnés dans les textes ni proposés dans l'appli ;
  leurs prompts et illustrations restent dans `descriptions-races.md` et `illustrations/gemini/`.
- Conséquences :
  - la règle « Déplacement 4 » n'existe plus dans le jeu de base : tous les héros ont Déplacement 3 ;
  - le plafond d'Instinct 18 ne vaut plus que pour le Pisteur et les Marqués (`progression.md`, plafonds) ;
  - la fouille améliorée et la nage n'ont plus de porteur : la Salamandre (fouille à distance) reste
    la seule aide à la fouille ;
  - les noms à trouver (peuple-oiseau, Loutres) ne sont plus urgents.
- **Point à surveiller : les Astréens.** Les secrets étant ouverts à tous (§7), il ne leur reste que
  « le faire mieux » et la direction de l'objectif. Leur talent est à renforcer pour valoir celui des
  autres races (par exemple : 1 fois par mission, révéler la tuile suivante avant d'y entrer, ou
  +1 Éclat de réserve plus marqué).

## 8. Équilibrage et rythme

- **Créatures plus dures** (v2, simulée) : +2 en attaque, dés de dégâts d'un cran au-dessus
  (Chenille d6, Phalène d6, Cracheur d6, Blaireau d10, Langue du Lumivore d8), PV ×1,4 par rapport à la
  colonne « 2 héros » du bestiaire. Le Lumignon part avec **33 charges**.
- **Brume** : budget fixé pour 2 héros. On part de **4 points par combat** *(à tester)* ; la question
  du budget selon le nombre d'Explorateurs disparaît.
- **Créatures** : peu de créatures, chacune plus intéressante. Les essaims (5 Chenilles au Chaos de
  pierres) sont réduits ; la table des PV selon le nombre de héros ne garde que la colonne « 2 ».
- **Lumignon** : charges de départ et coût du repos à recalibrer (moins de fouilles en parallèle).
- **XP** : l'XP de mission et le rythme de progression (`progression.md` §3) restent visés par héros ;
  à vérifier avec 2 héros.
- **Simulations** : `sim11` simule des groupes de 4. Une nouvelle simulation joue **toutes les paires**,
  aux niveaux 1, 5, 10, 15 et 20.

## 8 bis. Premières simulations (2026-12-08)

Détails : [simulations-duo.md](simulations-duo.md). Avec toutes les règles ci-dessus, la mission 1 passe
de 84 % à 93 % de victoires ; en supprimant le bonus de +1 aux dégâts à 2 héros, elle revient à **85 %**.
Trois problèmes ressortaient de la v1, corrigés en v2 (combats plus durs, Rempart sac à PV, familiers
à mission gratuite) : la v3 donne **82 %** de victoires, les deux chemins à égalité, et les échecs
se partagent entre la lanterne (10 %) et les héros (8 %). Problèmes de la v1 :

- **le combat ne menace presque plus les héros** (les familiers bloquent et encaissent) : toute la
  difficulté vient de la lanterne ;
- **le Rempart reste trop faible** (73 % ; Rempart + Tisseur à 63 %) ;
- **le raccourci est bien plus dur que le détour** (76 % contre 94 %).

## 9. Documents à mettre à jour

- ✅ `concept.md` (format, Brume, questions ouvertes) et `brume.md` (variante).
- ✅ `scenario/regles-script.md` : textes pour un binôme (« Vous êtes deux », choix à deux voix), Brume
  jouée par l'appli, peuple-oiseau et Loutres hors du jeu de base, secrets ouverts à tous, pas d'essaim
  de plus de 3 créatures. Mis à jour ici à la demande du 2026-12-08 : à signaler à la conversation
  « Règles des scripts ».
- ✅ `scenario/mission1.md` : introduction (« Vous êtes deux »), 2 essais aux signes, indices ouverts à tous.
  Rencontres réglées pour deux (2 Chenilles et 1 Phalène au Chaos de pierres, au lieu de 5 Chenilles).
- ✅ `progression.md` : §6 (campagne à 2 héros, nœud duo, remplacer un héros du duo), §7 (la Brume
  n'est plus prioritaire), §10 (le brief de classe demande le nœud duo).
- 🟨 Arbres des 6 classes : nœud duo proposé dans chaque `docs/arbres/*.md` (à valider). Reste : autonomie (§4) et choix du nœud remplacé, dans la conversation de chaque classe.
- ✅ `jeu/index.html` : relever un héros, règle « Ensemble », familiers équipiers (§6), Curiosités
  ouvertes (§7), 2 essais aux signes, Brume à 4 points, plus de +1 aux dégâts à 2 héros, Loutres et
  peuple-oiseau retirés du choix. Classes et familiers uniques dans l'écran de préparation (2 à 4 héros, 2 par défaut).
  Déjà fait : l'IA peut prendre le détour par la champignonnière à 2 héros, et la partie se lance à
  2 héros par défaut.

- ✅ Bible en ligne (2026-12-08) : PV et Maîtrise des classes, créatures (attaque, PV, dégâts), attaques
  des familiers, sorts du Rempart et du Passe-Ombre, sujet « Recentrage : 2 joueurs en coop » (s75) et
  sujets liés, tâches t16 (fait) et t23 à t26. `suivi.json` réexporté.
- ✅ Version jouable en ligne republiée (v0.4).
- ✅ Livret de règles (Doc en ligne) : mis à jour pour le jeu à deux (tâche t24).

## 10. Ordre de travail proposé

1. Héros à terre (§3) et règle « Ensemble » (§5) dans la simulation, puis simulation de toutes les
   paires de la mission 1 au niveau 1 : on voit quelles paires coincent.
2. Sorts de départ plus autonomes pour les classes qui coincent (Rempart, Tisseur, Élémentaliste
   d'abord).
3. Familiers et races (§6, §7).
4. Arbres : une conversation par classe.
5. Textes (règles des scripts, mission 1).
