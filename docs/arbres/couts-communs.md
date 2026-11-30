# Coûts en Éclats : règle commune appliquée aux 6 arbres (2026-11-30)

La règle est écrite dans le cadre commun : [docs/progression.md](../progression.md), §4,
« Coût des sorts en Éclats ». En bref :

- coûts de 1 à 6 Éclats selon la puissance ;
- coût maximal d'un nouveau sort : départ 1, Lisière 2, Pénombre 3, Profondeurs 4, Cœur du Voile 5 ;
- une amélioration coûte au plus 1 Éclat de plus que la version d'avant ;
- pouvoirs : 1 fois par combat, pour environ les deux tiers de la réserve au niveau 18 (Rempart 4,
  Tisseur 5, Lamesort 5, Pisteur 5, Passe-Ombre 5, Élémentaliste 6), et renforcés d'environ moitié ;
- +1 Éclat de coût vaut environ −1 PP ;
- le champ `cout` est écrit sur chaque nœud qui donne ou modifie un sort, et sur les pouvoirs.

## Ce qui a changé dans la bible (collection `arbres`)

**Aucun sort existant ne dépassait les plafonds.** Pour les 5 autres classes, j'ai donc seulement
ajouté le champ `cout` aux sorts et aux améliorations, en reprenant le coût déjà écrit dans leurs
effets (ou celui du sort de base, pour une amélioration). Leurs effets n'ont pas changé. Seuls les
**pouvoirs** changent : ils deviennent payants, et chacun est renforcé pour garder ses 5 PP.

Les fichiers `docs/arbres/<classe>.md` et `.html` des autres branches ne sont **pas** à jour :
chaque conversation de classe doit y reporter le champ `cout` et les nouveaux pouvoirs ci-dessous.

### Pouvoirs : avant → après

| Classe | Pouvoir | Coût | Avant (gratuit) | Après |
|---|---|---|---|---|
| Rempart | Égide absolue | 4 | jusqu'au prochain tour du Rempart | **pendant 2 rounds** |
| Rempart | Forteresse vivante | 4 | 2 rounds | **3 rounds** |
| Rempart | Citadelle | 4 | 2 rounds | **3 rounds** |
| Tisseur | Grand tissage | 5 | 2d6 PV | **3d6 PV** |
| Tisseur | Unisson | 5 | 1 action en plus, alliés à 4 cases | 1 action en plus, **alliés à 6 cases** (repli du 30/11) |
| Tisseur | Grande toile | 5 | créatures à 4 cases ; jet normal pour un boss | **à 6 cases ; jet à −3 pour un boss** |
| Lamesort | Mille lames | 5 | 4 attaques d8 | **6 attaques d8** |
| Lamesort | Marteau du Voile | 5 | d12 + d6 aux autres | **2d12 + d8 aux autres** |
| Lamesort | Lance céleste | 5 | d10 sur la ligne | **2d10 sur la ligne** |
| Pisteur | Pluie d'étoiles | 5 | d8 à 8 cases | **2d8 à 8 cases** |
| Pisteur | Hallali | 5 | jusqu'à la fin du round suivant | **pendant 2 rounds** (repli du 30/11, au lieu de 3) |
| Pisteur | Sceau du Voile | 5 | d8 en zone 3 × 3 | **2d8 en zone 3 × 3** |
| Passe-Ombre | Mille pas | 5 | 3 Lames d'ombre gratuites au plus | **4 au plus** (repli du 30/11, au lieu de 5) |
| Passe-Ombre | Ballet d'ombres | 5 | −2 Défense jusqu'à la fin du round | **−2 Défense pendant 2 rounds** |
| Passe-Ombre | Éclipse | 5 | 1 charge de lanterne, jusqu'au prochain tour | **5 Éclats au lieu de la charge, pendant 2 rounds** |
| Élémentaliste | Nova | 6 | 3d12 | **5d12** |
| Élémentaliste | Tempête élémentaire | 6 | d8 | **2d8** |
| Élémentaliste | Avatar | 6 | 2 tours | **3 tours, et sorts à −1 Éclat** |

### Coûts ajoutés (champ `cout`)

| Classe | Nœuds et coût |
|---|---|
| Rempart | racine Défi 1 · lis-b 1 · lis-c Mur de force 2 · pen-a1 1 · pen-b1 Appel 1 · pen-b2 1 · pen-c1 1 · pen-c2 Dôme de force 2 · pro-a1 1 · pro-b1 1 · pro-c2 2 · coe-a1 1 · coe-b1 1 · coe-b2 1 · coe-c1 2 · coe-c2 2 |
| Tisseur | lis-a Réveil 2 · lis-b 1 · lis-c 1 · pen-a1 1 · pen-b2 1 · pen-c1 1 · pen-c2 1 · pro-a1 1 · pro-a2 1 · pro-b1 1 · pro-c1 Toile 2 · coe-a1 2 · coe-b1 2 · coe-c1 1 · coe-c2 1 |
| Lamesort | lis-a Lames jumelles 2 · lis-b 1 · lis-bc 1 · lis-c 1 · pen-b2 1 · pro-a1 2 · pro-a2 1 · pro-b1 1 · pro-c2 2 · coe-a1 2 · coe-b1 2 · coe-c2 1 |
| Pisteur | lis-a 1 · lis-b 1 · lis-c 1 · lis-ca 1 · pen-a1 1 · pen-a2 2 · pen-c1 1 · pen-c2 1 · pro-a1 2 · pro-a2 2 · pro-c2 1 · coe-a1 1 · coe-a2 2 · coe-b1 1 · coe-c2 2 |
| Passe-Ombre | lis-a 1 · lis-b 1 · lis-c 1 · pen-b1 1 · pen-b2 1 · pen-c1 2 · pro-a1 1 · pro-a2 1 · pro-b2 1 · pro-c2 2 · coe-b1 2 · coe-b2 2 · coe-c1 1 · coe-c2 2 |
| Élémentaliste | voir [elementaliste.md](elementaliste.md), section « Coûts en Éclats » |

Deux cas où le coût dépend d'un autre nœud : Rempart coe-c1 (Mur-prison) suit le Mur de force
(2, ou 1 avec Mur souple) ; Tisseur coe-c1 (Entrave durable) vaut pour Entrave (1) et Toile (2).
J'ai noté le coût du sort principal.

## Points à vérifier

1. **Renforts des pouvoirs** : ils sont estimés, pas simulés. Le 30/11, trois renforts jugés trop
   forts par leurs conversations ont été ramenés : Hallali à 2 rounds (au lieu de 3), Unisson à
   1 action en plus à 6 cases (au lieu de 2 actions), Mille pas à 4 Lames (au lieu de 5).
   À l'inverse, **Mille lames** (Lamesort) semble trop faible : 6 d8 pour 5 Éclats, guère mieux que
   5 Lames ordinaires. Piste : 7 attaques ou un coût de 4. À trancher en simulation.
2. **Rempart** : un pouvoir à 4 Éclats pour une réserve de 7 reste lourd. À regarder en simulation.
3. Les **sujets des classes** (s63 à s66, s68) ne mentionnent pas encore la règle. Seul s67
   (Élémentaliste) est à jour.
4. L'onglet Progression de la bible (`files/index.html`) n'a pas été modifié. Il faudra y ajouter
   la règle de coût.
