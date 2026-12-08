# Arbres de progression — le cadre commun (v0.1)

> Validé le 2026-11-29. Ce cadre vaut pour les 6 classes et pour la Brume.
> Le contenu de chaque arbre (ses nœuds) se fera dans une conversation par classe,
> qui lit ce document en premier (modèle de brief au §10).

Rappels déjà validés, inchangés :

- XP pour passer au niveau suivant : 10 × niveau actuel. Niveau max 20 (1 900 XP en tout).
- À chaque niveau : +1 PV et 1 point d'arbre. Tous les 3 niveaux : +1 Maîtrise ou +1 Instinct
  (au choix du joueur). Tous les 5 niveaux : +1 Éclat. Tous les 10 niveaux : +1 Défense.
- Plafonds :
  - Maîtrise 16 ;
  - Instinct 16 (18 pour le Pisteur et les Marqués ; les Loutres, mises de côté, l'avaient aussi) ;
  - Défense 8 (10 pour le Rempart) ;
  - Éclats 10 (12 pour l'Élémentaliste, 11 pour le Tisseur, +1 pour les Astréens).
- 3 sorts au niveau 1. Les autres s'apprennent dans l'arbre.
- Profondeurs : Lisière (niveaux 1–5), Pénombre (6–10), Profondeurs (11–15), Cœur du Voile (16–20).

## 1. Principes

- **Progression horizontale** : l'arbre donne des **options** (sorts, effets, aptitudes), pas
  de gros chiffres. Les gains automatiques (PV, Maîtrise ou Instinct, Éclats, Défense)
  restent **hors de l'arbre**.
- **Un arbre propre à chaque classe**, sans tronc commun. Ce qui est partagé vient déjà
  de la race, du familier et de l'équipement.
- **Choisir librement, mais pas n'importe comment** : on mélange les branches comme on veut,
  mais chaque nœud demande un nœud voisin au palier d'avant.

## 2. Forme de l'arbre : un éventail avec des passerelles

```
                  [POUVOIR A]   [POUVOIR B]   [POUVOIR C]     niv. 18+ (1 seul)
Cœur (16-20)       A1   A2       B1   B2       C1   C2        6 nœuds
Profondeurs (11-15) A1   A2       B1   B2       C1   C2        6 nœuds
Pénombre (6-10)    A1   A2       B1   B2       C1   C2        6 nœuds
                     \  /    ab    \  /    bc    \  /   ca
Lisière (3-5)         A    ─────    B    ─────    C   ───(A)   3 nœuds + 3 passerelles
                        \           |           /
                              RACINE (niv. 2)                 talent unique de classe
```

- **Racine** : le talent unique de la classe. C'est le **premier point**, au **niveau 2**,
  après la première mission. Elle est obligatoire et ouvre l'arbre.
- **3 branches** (A, B, C), fondées sur les styles de jeu de la classe.
- **Lisière** : 3 nœuds de branche (A, B, C) et **3 passerelles** (ab, bc, ca) entre
  les branches voisines. Les branches forment un anneau : C touche aussi A.
  Une passerelle s'ouvre si l'on a le nœud de l'une des deux branches qu'elle relie.
  Elle **compte pour les deux branches**.
- **Pénombre, Profondeurs, Cœur** : chaque branche se divise en **2 voies**, soit
  **2 nœuds par branche et 6 nœuds par palier**. Les 6 voies forment un anneau :
  A1 A2 B1 B2 C1 C2, puis C2 touche A1.
- **Accès** : un nœud s'ouvre si l'on possède, au palier précédent, **un nœud de sa voie
  ou de la voie voisine** reliée par un trait. Au premier palier de voies (Pénombre),
  le « palier précédent » est la Lisière : le nœud de la branche ou une passerelle voisine.
  L'appli dessine ces liens. Elle grise ce qui n'est pas encore accessible.
- **Pouvoirs** : 3 par classe, un au sommet de chaque branche. Il est accessible dès le
  **niveau 18**, avec **au moins 5 nœuds dans la branche** (les passerelles comptent, la racine non).
  **Un seul pouvoir par héros.**
- **Total** : 28 nœuds (racine, 6 + 6 + 6 + 6, et 3 pouvoirs) pour 19 points, plus 3 bonus au plus.
  On ne prend donc jamais tout.
- **Points non dépensés** : ils sont gardés. On peut toujours dépenser un point dans un palier
  plus bas déjà ouvert.

## 3. Rythme

| Niveau | Ce qui s'ouvre | Points disponibles |
|---|---|---|
| 1 | 3 sorts de départ | 0 |
| 2 | Racine (talent de classe) | 1 |
| 3 à 5 | Lisière : 3 nœuds de branche et 3 passerelles | 3 |
| 6 à 10 | Pénombre : 6 nœuds | 5 |
| 11 à 15 | Profondeurs : 6 nœuds | 5 |
| 16 à 20 | Cœur du Voile : 6 nœuds, et le pouvoir dès le niveau 18 | 5 |

- **Rythme visé** :
  - la mission 1 mène au niveau 3 (30 XP) ;
  - ensuite, environ 1 niveau par mission jusqu'au niveau 10 ;
  - puis environ 1 niveau toutes les 1,5 mission ;
  - le niveau 20 arrive vers la **25e mission**.
- L'XP des créatures et des missions grandit donc avec la profondeur. Visée :
  - environ 10 × niveau XP par mission en Lisière et en Pénombre ;
  - environ 7 × niveau XP par mission ensuite.

  À vérifier par simulation.
- **Points bonus** : **3 au plus** dans toute la campagne. Un point se gagne en battant le boss
  de fin de la Pénombre, des Profondeurs ou du Cœur du Voile, ou en réussissant un passage
  secret ☠☠☠☠ ou plus.
- **Réinitialisation** (remise à zéro complète, on replace tous ses points) :
  - gratuite quand le groupe passe à une **nouvelle profondeur**, entre deux missions ;
  - ou à tout moment hors mission, avec un objet rare : l'**Écho du Voile**, trouvé dans
    la brume (1 ou 2 par profondeur).

## 4. Types de nœuds et budget de puissance

**Types** (une classe peut tous les utiliser) :

1. **Nouveau sort** : un sort « plus tard » de la collection Sorts, ou un sort nouveau.
2. **Amélioration d'un sort** : coût, portée, dé de dégâts, effet en plus. L'amélioration
   **remplace** la version de base : il n'y a pas de nouvelle carte, juste la carte améliorée.
   Exemple : Étincelle d6 → Trait de feu d8.
3. **Passif de combat** : un effet toujours actif, ou qui se déclenche seul.
4. **Aptitude d'exploration** : fouille, Souffle, balise, lanterne, PNJ, pièges.
   **Au moins 1 par branche.**

**Sorts** : aucune limite de sorts actifs. Un héros de niveau 20 connaît environ 8 à 10 sorts.
Les Éclats (10 à 12) font la limite naturelle.

**Budget de puissance**. L'unité est le **point de puissance (PP)**. 1 PP, c'est l'une de ces options :

- monter un sort d'un cran de dé (d4 → d6 → d8 → d10 → d12) ;
- +1 pour toucher pendant tout un combat ;
- −1 Éclat sur un sort qui en coûte 2 ;
- un sort de niveau 1 de plus, par exemple d6 pour 1 Éclat ;
- +1 case de portée, ou +1 cible, sur un sort de zone ou à rebond (environ 0,5 PP) ;
- en exploration : +2 à un type de test (fouille, désamorçage, PNJ…), ou un petit effet
  1 fois par mission (+2 charges, un Souffle rendu à tous…).

| Palier | Budget d'un nœud |
|---|---|
| Racine | 1 PP |
| Lisière | 1 PP |
| Pénombre | 1,5 PP |
| Profondeurs | 2 PP |
| Cœur du Voile | 2,5 PP |
| Pouvoir | 5 PP, utilisable 1 fois par combat |

Les créatures plus profondes compensent cette montée douce. Écart toléré entre
deux classes, palier par palier : **10 %** au plus.

**Coût des sorts en Éclats** (ajouté le 2026-11-30, commun à tous les arbres) :

- La réserve d'Éclats grandit avec les niveaux. Les sorts coûtent donc **de 1 à 6 Éclats**
  selon leur puissance.
- **Coût maximal d'un nouveau sort** selon le palier où il s'apprend :

  | Palier | Départ | Lisière | Pénombre | Profondeurs | Cœur du Voile |
  |---|---|---|---|---|---|
  | Coût max | 1 | 2 | 3 | 4 | 5 |

- **Une amélioration coûte au plus 1 Éclat de plus que la version d'avant.** Comme elle remplace la
  carte, elle ne doit pas faire perdre un petit sort pas cher. Les gros effets coûteux sont donc
  de **nouveaux sorts**, qui s'ajoutent à la main.
- **Pouvoirs** : ils restent limités à 1 fois par combat et coûtent environ **les deux tiers de la
  réserve de la classe au niveau 18** :

  | Classe | Rempart | Tisseur | Lamesort | Pisteur | Passe-Ombre | Élémentaliste |
  |---|---|---|---|---|---|---|
  | Réserve au niveau 18 | 7 | 9 | 8 | 8 | 8 | 10 |
  | Coût du pouvoir | 4 | 5 | 5 | 5 | 5 | 6 |

  Un pouvoir payant est **renforcé d'environ moitié** par rapport à une version gratuite, et garde
  son budget de 5 PP.
- **Budget** : +1 Éclat de coût vaut environ −1 PP (c'est l'inverse de « −1 Éclat = 1 PP »). Un sort
  qu'on rend plus cher doit gagner un effet plus fort.
- Le coût est écrit sur chaque nœud qui donne ou modifie un sort (champ `cout` dans la bible),
  ainsi que sur les pouvoirs.

## 5. Liens avec le reste

- **Talents de race** : ils s'améliorent **automatiquement, hors de l'arbre**, d'un palier
  aux niveaux **6, 11 et 16**. Les 19 points restent pour la classe.
  - **Marqués**, éveil par paliers :
    - Lisière : Révélations ;
    - Pénombre (niveau 6) : atout du familier 2 fois par combat ;
    - Profondeurs (niveau 11) : pas de perte de Souffle pendant 2 tours ;
    - Cœur du Voile (niveau 16) : Fusion avec le familier sans épuisement (voir ci-dessous, à confirmer).
  - **Humains** : au niveau 6, Inventeur gagne l'**Atelier**. Entre deux missions,
    l'Humain améliore 1 équipement, à lui ou à un allié, avec des matériaux trouvés en fouillant.
  - Paliers des autres races : à écrire (une conversation par race, ou avec les classes).
- **Familiers** : un **niveau de Lien** de 1 à 4, qui monte **seul à chaque profondeur**.
  Le familier ne prend pas de points d'arbre. Ce schéma suit le modèle actuel du familier
  (une mission et un atout) :
  - Lien 1 (Lisière) : mission (1 action, 4 cases) et atout 1 fois par combat ;
  - Lien 2 (Pénombre) : mission améliorée (6 cases, ou un effet plus fort selon le familier) ;
  - Lien 3 (Profondeurs) : **Fusion**, héros et familier fusionnent 1 à 2 tours,
    1 fois par mission, puis le familier est épuisé jusqu'à la fin du combat ;
  - Lien 4 (Cœur du Voile) : atout 2 fois par combat.
- **Équipement et objets** : ils changent les caractéristiques (dans les plafonds) et peuvent
  renforcer un sort (par exemple « +1 cran de dé à Lame »). Ils **ne donnent jamais de nœud**.
  Seules exceptions : l'Écho du Voile (réinitialisation) et les points bonus.

## 6. Campagne et table

> Recentrage à 2 joueurs (2026-12-08, voir [duo.md](duo.md)) : une campagne se joue avec **2 héros**
> (en solo, un joueur mène les deux). Chaque arbre reçoit un **nœud duo** qui joue avec le partenaire
> (règle Ensemble : +2 pour toucher une créature déjà attaquée par l'autre héros ce round).

- **Nouveau héros en cours de campagne** (un héros remplacé dans le binôme) :
  - il commence au **niveau du héros le plus bas, moins 1** ;
  - son arbre est rempli tout de suite ;
  - il gagne **+50 % d'XP** jusqu'à rattraper le groupe ;
  - il ne reçoit pas les points bonus déjà gagnés par le groupe.
- **À table** :
  - l'arbre complet se voit et se remplit **dans l'appli** ;
  - chaque sort appris ou amélioré a sa **carte** devant le joueur ;
  - les passifs et aptitudes tiennent en **une ligne par nœud** sur la fiche du héros.
- **Sauvegarde** :
  - automatique sur l'appareil (hors ligne) ;
  - **export et import d'un fichier** pour changer d'appareil ou partager ;
  - plusieurs campagnes, chacune avec son groupe et sa Brume ;
  - pas de compte.

## 7. La Brume

> Depuis le recentrage à 2 joueurs, le **joueur Brume est une variante**, plus une priorité :
> par défaut l'appli joue la Brume. Le cadre ci-dessous reste valable pour les deux cas.

- **Niveaux** : même courbe d'XP que les héros (10 × niveau), niveau max 20. Le niveau
  de la Brume ne dépasse jamais celui du héros le plus haut de la campagne.
- **Arbre** : même cadre que les héros (racine au niveau 2, 4 paliers, passerelles, pouvoir
  au niveau 18, 1 point par niveau). Ses 3 branches :
  - **Croissance** : créatures (nouvelles espèces, variantes, invocations) ;
  - **Obscurité** : événements (plus forts, plus nombreux, vol de lumière et de Souffle) ;
  - **Cœur du Voile** : boss (nouveaux pouvoirs, phases).

  Les passerelles relient Croissance et Obscurité (embuscades), Obscurité et Cœur (arènes),
  Cœur et Croissance (serviteurs).
- **Budget d'invocation** :
  - le scénario le fixe selon la profondeur : 5 points par combat en Lisière, la suite après les tests ;
  - l'arbre **ne l'augmente jamais** : il apporte des options ;
  - les réductions de coût valent **1 point par combat au plus**, tous nœuds confondus ;
  - le total conseillé reste calculé sur le budget de base.
- **Appartenance** :
  - la Brume appartient à la **campagne**, pas au joueur ;
  - elle grandit que le rôle soit tenu par un joueur ou par l'appli ;
  - en mode auto, l'appli choisit ses nœuds selon une règle simple (à écrire) ;
  - changer de joueur Brume ne remet rien à zéro.
- **XP** : règle actuelle (10 + 1 par point gardé + 5 par héros à terre), voir [brume.md](brume.md).

## 8. Vérifier l'équilibre

1. **Contrôle du budget** :
   - chaque conversation de classe note le budget de chaque nœud ;
   - un tableau compare les 6 classes palier par palier, avec un écart de 10 % au plus.
2. **Simulations par niveau** :
   - 240 parties par cas, aux niveaux 1, 5, 10, 15 et 20 ;
   - avec des arbres types, l'un spécialisé (une branche) et l'autre mélangé ;
   - victoire visée : **75 à 90 %** à la profondeur du niveau ;
   - aucune classe ne doit dépasser de plus de 5 points la moyenne des classes.

## 9. Questions ouvertes

- **XP de la Brume** : avec la règle actuelle (environ 20 XP par mission), elle restera loin
  derrière les héros. Faut-il la multiplier selon la profondeur ?
- **Fusion des Marqués** : la Fusion arrive pour tous au Lien 3. Le palier Cœur du Voile
  des Marqués devient donc « Fusion sans épuisement » : à confirmer.
- **Autres paliers de race** : ceux des Mah et des Astréens (peuple-oiseau et Loutres : mis de côté pour une extension)
  aux niveaux 6, 11 et 16.
- **Règle de choix des nœuds** de la Brume en mode auto.
- **Budget d'invocation** et **XP des créatures** par profondeur, à fixer par simulation.

## 10. Brief pour une conversation de classe (modèle)

> **Arbre de progression : [CLASSE]**
>
> Tu travailles sur PoundaGame. Réponds en français.
>
> **À lire d'abord** :
> 1. `docs/progression.md`, le cadre commun (obligatoire, il prime sur le reste).
> 2. La bible : onglet Progression, le sujet de la classe ([s63 à s68]) et la collection
>    `data/projet/sorts`, filtrée sur la classe (sorts de départ et sorts « plus tard »).
> 3. `jeu/index.html` pour voir la classe en jeu (mission 1).
>
> **À produire, avec moi, par petits lots de questions** :
> 1. Les 3 branches de la classe (nom FR/EN, style de jeu) et la racine (talent unique).
> 2. Les 28 nœuds :
>    - Lisière : 3 nœuds de branche et 3 passerelles ;
>    - 6 nœuds par palier en Pénombre, Profondeurs et Cœur ;
>    - 3 pouvoirs.
>
>    Pour chaque nœud : id, palier, voie, type, nom FR/EN, effet FR/EN, budget (PP),
>    prérequis. Au moins 1 aptitude d'exploration par branche.
> 3. Le tableau de budget de la classe : somme par palier, comparée aux budgets cibles
>    (1 / 1,5 / 2 / 2,5 / pouvoir 5).
> 4. Deux arbres types pour les simulations : un spécialisé et un mélangé.
> 5. Le **nœud duo** de la classe (recentrage à 2 joueurs, voir `docs/duo.md`) : un effet qui joue
>    avec le partenaire ou son familier.
>
> **À écrire à la fin** : une collection `data/projet/arbres` dans la bible (un document
> par nœud, champ `classe`), la mise à jour du sujet de la classe, et
> `docs/arbres/[classe].md` dans le dépôt. Ne change pas le cadre commun sans me le demander.
