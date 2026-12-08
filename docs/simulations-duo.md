# Simulations du jeu à deux — mission 1 (v1, 2026-12-08)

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
