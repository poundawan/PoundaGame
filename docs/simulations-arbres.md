# Simulations des arbres de progression (v11, 2026-11-30)

> Script : [`tools/simulation/sim11.py`](../tools/simulation/sim11.py), rapport :
> [`sim11_rapport.py`](../tools/simulation/sim11_rapport.py).
> Résultats bruts : `sim11_rapport.json` et `sim11_pouvoirs.json`.
> Arbres testés : les deux arbres types de chaque classe, tels qu'écrits sur les branches
> `arbres/<classe>`, avec les coûts en Éclats de la règle commune du 30/11.

## 1. Méthode

- **Mission** : 3 combats (Chaos de pierres, champignonnière, Lumivore). Entre deux combats,
  2 tours de repos (+3 PV et +1 Éclat chacun). Chaque héros a 1 potion de soin et 1 potion de
  second souffle.
- **Groupes** : 4 héros de classes différentes. La classe testée a son arbre imposé ; les 3 autres
  classes sont tirées au hasard, chacune avec l'un de ses deux arbres. 2 000 missions par cas,
  3 000 pour les pouvoirs. Marge d'erreur : environ ±2 points.
- **Niveaux** : 1, 5, 10, 15 et 20. Le héros prend les nœuds de son arbre type jusqu'à ce niveau.
  Il reçoit aussi les gains automatiques :
  - +1 PV par niveau ;
  - +1 Éclat tous les 5 niveaux ;
  - +1 Défense tous les 10 niveaux ;
  - tous les 3 niveaux, +1 Maîtrise puis +1 Instinct, en alternance.
- **Créatures plus profondes** : il n'y a pas encore de bestiaire au-delà de la Lisière.
  Hypothèse retenue, par profondeur : +2 en attaque, +1 en Défense et +1 cran de dé de dégâts.
  Leurs PV sont multipliés par un facteur **K**. Ce facteur est réglé à chaque niveau pour que la
  moyenne des groupes gagne environ 82 % des missions.
- **Ce que le modèle ne voit pas** :
  - il n'y a pas de plateau : le placement (Passe-Ombre, murs du Rempart, Lien léger) est approché
    par des probabilités, donc sans doute sous-estimé ;
  - les aptitudes d'exploration ne comptent pas en combat ;
  - les familiers et l'équipement ne sont pas joués ;
  - les héros suivent des règles simples, pas un vrai joueur.

## 2. Puissance du groupe selon le niveau

| Niveau | Profondeur | K (créatures de la profondeur) | K (créatures de la Lisière) |
|---|---|---|---|
| 1 | Lisière | 1,00 | 1,00 |
| 5 | Lisière | 1,24 | 1,22 |
| 10 | Pénombre | 1,33 | 1,60 |
| 15 | Profondeurs | 1,60 | 2,03 |
| 20 | Cœur du Voile | 1,60 | 2,36 |

- **Contrôle** : au niveau 1, K = 1,00 donne 81 % de victoires. C'est le même chiffre que la mission 1
  jouable, donc le modèle est bien calé.
- **Contre les créatures de la Lisière**, un groupe de niveau 20 encaisse des créatures
  2,4 fois plus résistantes qu'un groupe de niveau 1. La progression reste douce, comme voulu
  (une progression « horizontale »).
- **Conseil pour les bestiaires**. Avec l'hypothèse d'attaque, de Défense et de dégâts ci-dessus,
  les PV des créatures devraient être multipliés par environ :

  | Profondeur | Pénombre | Profondeurs | Cœur du Voile |
  |---|---|---|---|
  | Multiplicateur de PV | × 1,3 | × 1,6 | × 1,6 |

  Le groupe reste alors autour de 80 % de victoires. Au Cœur du Voile, il ne faut pas plus de PV
  qu'en Profondeurs : les niveaux 16 à 20 apportent peu de puissance de plus (voir les pouvoirs, §4).

## 3. Équilibre entre classes (victoires des groupes qui contiennent la classe)

Écart à la moyenne, en points. Le cadre tolère **5 points au plus**.

| Classe / arbre | Niv. 1 | Niv. 5 | Niv. 10 | Niv. 15 | Niv. 20 |
|---|---|---|---|---|---|
| Rempart spécialisé (Égide) | −5,0 | **−11,2** | **−9,1** | **−9,9** | **−10,5** |
| Rempart mélangé (Bastion + Murs) | −3,8 | **−12,0** | **−11,4** | **−13,6** | **−11,0** |
| Tisseur spécialisé (Guérisseur) | −0,2 | +0,8 | −1,8 | −4,9 | **−8,6** |
| Tisseur mélangé (Force + Entrave) | +2,0 | −0,2 | **+6,7** | **+6,2** | **+7,4** |
| Lamesort spécialisé (Danseur) | +5,0 | **+5,2** | +3,8 | +1,5 | +0,5 |
| Lamesort mélangé (Gardien-phalange) | **+5,7** | **+8,0** | +1,3 | −0,5 | −1,8 |
| Pisteur spécialisé (Tir) | −0,5 | +4,6 | **+8,2** | +4,1 | **+15,2** |
| Pisteur mélangé (Chasse et Pièges) | +0,3 | +1,9 | −1,7 | −0,0 | **−8,8** |
| Élémentaliste spécialisé (Puissance) | −1,0 | +0,5 | +3,4 | **+14,9** | **+12,5** |
| Élémentaliste mélangé (Étendue et Flux) | −1,2 | +1,7 | +0,8 | **+10,9** | **+11,1** |
| Passe-Ombre spécialisé (Voie du Pas) | −1,0 | −2,2 | −2,3 | −2,3 | +1,5 |
| Passe-Ombre mélangé | −0,7 | +2,7 | +1,8 | **−6,2** | **−7,0** |

Au niveau 1, aucun nœud n'est encore pris : les écarts de cette colonne viennent des classes
elles-mêmes (le Lamesort y est déjà un peu fort).

**Ce qui ressort** :

1. **Le Rempart est en retard à tous les niveaux** (−10 points environ dès le niveau 5).
   - Sa réserve d'Éclats est petite (4 au départ, 7 au niveau 18), et il la dépense en Défi, Armure et Riposte.
   - Il ne fait presque pas de dégâts (6 à 18 par mission).
   - Ses nœuds protègent peu : une interception par combat, +1 Défense aux voisins.

   Le modèle sans plateau sous-estime sûrement ses murs et son placement, mais pas à ce point.
   Pistes, au choix :
   - +1 Éclat de réserve ;
   - Défi gratuit 1 fois par round ;
   - des nœuds de Lisière et de Pénombre plus forts en protection.
2. **L'Élémentaliste domine à partir du niveau 15** (+11 à +15), avec ses deux arbres.
   - Les causes : les zones automatiques (Avalanche), Coup de grâce, Économe, Surcharge
     et les rebonds automatiques (Conducteur).
   - Il démarre aussi avec 4 sorts au lieu de 3.

   À surveiller en premier : **Coup de grâce**, **Avalanche** et **Économe**.
3. **Le Pisteur dépend de son arbre** : le spécialisé Tir finit à +15, le mélangé Pièges à −9 au
   niveau 20. Trait d'aube et Trait de midi (d12 à 1 Éclat) et Tempête de traits sont très
   rentables. Les pièges le sont peu, et Hallali est faible (§4).
4. **Le Tisseur Guérisseur décroche en haut** (−9 au niveau 20). Une grande partie de ses soins
   tombe sur des alliés déjà en bonne santé, et Grand tissage ne se déclenche presque jamais
   (il faut au moins 2 alliés sous la moitié de leurs PV). Le Tisseur Force + Entrave est,
   lui, au-dessus de la limite (+6 à +7), grâce à Double lien et Frappe tissée.
5. **Le Passe-Ombre mélangé faiblit aux niveaux 15 et 20** (−6 à −7). Ses sorts de placement
   comptent peu dans un modèle sans plateau : à vérifier en partie réelle.
6. **Le Lamesort** est un peu fort tôt (+5 à +8 aux niveaux 1 et 5), puis reste dans la moyenne.

## 4. Les pouvoirs (niveau 20)

Victoires des groupes qui contiennent la classe, au niveau 20 :
- avec le pouvoir payant (coût de la règle commune) ;
- avec le même pouvoir sans coût en Éclats ;
- sans pouvoir du tout.

| Classe / pouvoir | Payant | Gratuit | Sans | Lancé par mission |
|---|---|---|---|---|
| Rempart · Égide absolue (4) | 72,2 % | 76,6 % | 74,8 % | 1,9 |
| Rempart · Forteresse vivante (4) | 69,1 % | 73,3 % | 73,3 % | 2,0 |
| Tisseur · Grand tissage (5) | 73,2 % | 73,4 % | 72,8 % | **0,0** |
| Tisseur · Grande toile (5) | 86,9 % | 89,6 % | 86,8 % | 1,7 |
| Lamesort · Mille lames (5) | 81,4 % | 89,8 % | 82,8 % | 1,7 |
| Lamesort · Marteau du Voile (5) | 78,5 % | 84,7 % | 80,7 % | 1,6 |
| Pisteur · Pluie d'étoiles (5) | 95,7 % | 99,0 % | 96,9 % | 1,8 |
| Pisteur · Hallali (5) | 70,7 % | 71,8 % | 71,8 % | 0,8 |
| Élémentaliste · Nova (6) | 92,3 % | 95,9 % | 93,7 % | 1,4 |
| Élémentaliste · Tempête élémentaire (6) | 91,0 % | 96,0 % | 90,1 % | 1,8 |
| Passe-Ombre · Mille pas (5) | 81,7 % | 98,2 % | 82,5 % | 1,9 |
| Passe-Ombre · Ballet d'ombres (5) | 74,6 % | 80,8 % | 78,8 % | 1,6 |

**Les pouvoirs payants ne rapportent rien** : le résultat avec le pouvoir payant est égal ou
inférieur à celui sans pouvoir, pour presque tous. Leur coût (4 à 6 Éclats, soit les deux tiers
de la réserve) prend les Éclats des sorts ordinaires. Leur effet vaut pourtant quelque chose : sans coût, ils
rapportent de +2 à +16 points. **Mille pas** gratuit est même trop fort (+16).

- **Hallali** et **Unisson** donnent des actions en plus, mais chaque action coûte un Éclat
  (« pas de sort gratuit ») : sans Éclats, ces actions ne servent à rien.
- **Grand tissage** ne part presque jamais : sa condition est trop rare.
- **Mille lames** à 7 attaques au lieu de 6 : 82,8 % contre 80,6 %, gain faible.

Pistes, au choix :
- un coût de **2 ou 3 Éclats** ;
- ou **gratuits** et alors gardés à leur force d'avant la règle commune ;
- ou payés par autre chose que les Éclats (une charge de lanterne, la fin de l'atout du familier).

## 5. À décider

1. **Coût des pouvoirs** : le baisser, le supprimer, ou le payer autrement (§4).
2. **Rempart** : le renforcer (réserve, Défi, nœuds de protection).
3. **Élémentaliste** : affaiblir Coup de grâce, Avalanche ou Économe, et trancher ses 4 sorts de départ.
4. **Pisteur** : rapprocher ses deux arbres (Trait de midi moins rentable, pièges plus forts).
5. **Tisseur** : rendre Grand tissage utilisable ; surveiller Double lien et Frappe tissée.
6. **Bestiaires** : PV des créatures × 1,3 en Pénombre et × 1,6 en Profondeurs et au Cœur du Voile,
   avec +2 en attaque, +1 en Défense et +1 cran de dégâts par profondeur.

Ces écarts viennent d'un modèle sans plateau. Ceux du Rempart, de l'Élémentaliste et des pouvoirs
sont assez nets pour être pris au sérieux. Pour le Passe-Ombre, il faut le confirmer en partie réelle.
