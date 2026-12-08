# La Brume jouée — règles de travail (v0.1)

> Règles codées dans la mission 1 jouable (`jeu/index.html`, v0.3). Les chiffres sont à confirmer par les tests.
>
> **7 décembre 2026 : le jeu est recentré sur 2 joueurs en coopération** ([duo.md](duo.md)).
> La Brume jouée par l'appli devient le mode normal ; la Brume jouée par un joueur reste une
> **variante non prioritaire**, et son arbre (§7) est mis en attente. Budget à refixer pour 2 héros.

## 1. Le rôle

La Brume peut être jouée **par l'appli (mode auto)** ou **par un joueur**.

Le joueur Brume **déclenche les événements** et **contrôle toutes les créatures, boss compris**.
Il n'est ni forcément avec, ni forcément contre les Explorateurs : il joue comme il veut,
et ses récompenses (§5) récompensent deux styles opposés, l'économie ou la menace.

En mode auto, l'appli suit exactement les mêmes règles, budget compris.

## 2. Les points d'invocation

- À **chaque combat**, la Brume reçoit **4 points d'invocation** (jeu à deux, 2026-12-08 ; 5 avant le recentrage).
- Les points non dépensés **sont gardés** et s'ajoutent à ceux du combat suivant.
- Coût selon le rang de la créature :

| Rang | Coût | Créatures (mission 1) |
|---|---|---|
| Normale | 1 | Chenille de lueur, Vesse-de-loup, Cracheur de spores |
| Élite | 3 | Phalène mange-lumière, Blaireau des souches |
| Boss | 5 | Lumivore (avec son Leurre) |

- Le boss ne s'invoque pas ailleurs que dans sa tuile dans cette mission (peut-être plus tard).
- **Quand invoquer** : au début du combat, puis au début de chaque Phase de la Brume (renforts).
- **Où** : sur une case libre, praticable, à **3 cases ou plus** de tout héros
  (ou sur les cases d'apparition de la tuile).

## 3. Créatures fixes et créatures conseillées

Les rencontres fixes sont réduites à un **socle**. L'appli affiche le **total conseillé**,
qui correspond aux rencontres actuelles (déjà équilibrées par les simulations).

| Tuile | Socle fixe | Conseillé (total) | Points pour atteindre le conseillé |
|---|---|---|---|
| Chaos de pierres | 2 Chenilles + 1 Phalène | 5 Chenilles + 1 Phalène | 3 |
| Saulaie brumeuse | 1 Phalène | 2 Phalènes | 3 |
| Champignonnière | 1 Cracheur + 1 Vesse | 2 Cracheurs + 1 Vesse + Blaireau | 4 |
| Clairière du Lumivore | Lumivore + Leurre | + 2 Cracheurs en phase 2 | 2 |

Avec 4 points par combat (5 avant le recentrage à deux), une Brume qui suit les conseils garde des points à chaque combat
(environ 6 en fin de mission). Une Brume qui dépense tout rend la mission nettement plus dure.
Le bon nombre de points sera fixé par les tests.

## 4. Le boss

La Brume contrôle le Lumivore : elle choisit la cible de la Langue (portée 4),
qui le Leurre tente d'attirer, et **quand plonger** dans le mycélium une fois sous la
moitié de ses PV (au lieu d'une plongée automatique). La phase 2 n'invoque plus de
Cracheurs gratuits : la Brume les paie avec ses points.

## 4 bis. Qui voit l'écran

- **Brume jouée par un joueur** : il est **le seul à voir l'écran**. Les Explorateurs jouent
  sur le plateau physique et lui annoncent leurs actions et leurs dés ; il les saisit dans l'appli,
  qui lui montre en plus ses points, ses événements et ses créatures.
- **Brume en mode auto** : les Explorateurs partagent l'écran, et **tout ce qui concerne la
  Brume est caché** (points restants, événements encore disponibles, intentions des créatures).
  On ne voit que ce qui arrive sur le plateau.

## 5. Les événements d'exploration

Pendant l'exploration, la Brume peut déclencher **un événement par tuile**, quand elle veut.
Elle dispose de **3 événements pour la mission** (compteur séparé des points d'invocation) :

- **Les fougères s'agitent** (Sous-bois seulement) : 3 Chenilles surgissent, un combat commence
  (la Brume reçoit ses points de combat comme d'habitude).
- **Brume épaisse** : le prochain départ coûte +1 charge.
- **Racines** : la Brume ferme une sortie de son choix jusqu'au prochain repos.
- **Lueur trompeuse** : la Brume choisit un héros, qui teste son Instinct ; raté, il perd 2 Éclats.

En mode auto, l'appli n'utilise que « Les fougères s'agitent », une fois sur deux, comme avant.

## 6. L'expérience de la Brume

À la fin de la mission :

- **+10 XP** de participation ;
- **+1 XP par point d'invocation non dépensé** ;
- **+5 XP par héros à terre**.

## 7. L'arbre de progression

Cadre validé : voir [progression.md](progression.md) §7. La Brume a des niveaux (même courbe
que les héros, plafonnée au héros le plus haut) et un arbre sur le même modèle, avec 3 branches :

- **Croissance** : créatures (nouvelles espèces, variantes, invocations).
- **Obscurité** : événements plus forts, vol de lumière et de Souffle.
- **Cœur du Voile** : nouveaux pouvoirs et phases pour les boss.

L'arbre n'augmente jamais le budget d'invocation (fixé par la profondeur). Les réductions de coût
valent 1 point par combat au plus. La Brume appartient à la campagne, pas au joueur.

## 8. Dans l'appli

- Écran de préparation : « La Brume : jouée par l'appli / jouée par un joueur ».
- Joueur Brume : une carte « La Brume » montre ses points, ses événements restants et l'XP prévue.
  Au combat : mise en place (invocations, nombre conseillé), puis à chaque Phase de la Brume :
  renforts, puis chaque créature à son tour (se déplacer, attaquer, s'enterrer pour le Blaireau ;
  Leurre, Langue et plongée pour le Lumivore). Les créatures endormies ou attirées par le Lynx
  agissent seules, comme le veut la règle.
- Mode auto : la carte est cachée ; l'appli invoque le nombre conseillé et garde le reste.
  Les simulations jouent toujours la Brume en mode auto.
- Simulations (240 parties par cas) : taux de victoire de 76 à 91 % selon le groupe et le chemin,
  comme avant le changement ; la Brume auto finit avec environ 9 points gardés.

## 9. Questions ouvertes

- Le budget de points par combat est désormais fixé pour 2 héros : 4 points proposés, à tester ([duo.md](duo.md) §8).

Nom retenu pour le rôle : **la Brume** (le « Voile » reste le nom des lieux).
