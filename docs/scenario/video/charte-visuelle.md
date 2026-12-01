# Charte visuelle de la vidéo d'introduction — prompts Gemini

But : dessiner une fois pour toutes les éléments qui reviennent dans la vidéo, pour que tous les
plans se ressemblent. Ces images servent ensuite de **références** pour créer l'image de départ
de chaque plan, que l'on anime.

Comme pour les peuples ([descriptions-races.md](../../descriptions-races.md)), chaque prompt est
autonome : le copier tel quel dans Gemini en joignant l'image de l'Humain
(`docs/illustrations/gemini/humain-v1.jpg`) comme référence de style.

Règles d'univers à respecter : brume nacrée et irisée (jamais un brouillard noir), lumière dorée
et chaude, faune et flore européennes. Lugdon s'inspire de Lyon sans la copier : pas de monument
reconnaissable, pas de bougies aux fenêtres, rien qui évoque la Fête des Lumières.

## Ordre de travail

| # | Élément | Pourquoi il compte | Plans | Fichier |
|---|---|---|---|---|
| 1 | Le grand Lumignon et le lumignon de poche | Objet central du jeu, doit être identique partout | 10, 11, 15, 16 | ✅ v2 `charte-c1-lumignon.jpg` |
| 2 | La Brume et la Lisière | Décor le plus présent ; mur de brume « en cascade » retenu | 1, 2, 3, 7, 16 | ✅ `charte-c2-lisiere.jpg` |
| 3 | Lugdon, vue d'ensemble | La ville doit garder la même forme d'un plan à l'autre | 8, 12, 13 | ✅ v1 `charte-c3-lugdon.jpg` (coupoles bleu ciel : la règle des prompts de plans les remet en bleu nuit) |
| 4 | La Colline des Sages | Tours des mages | 9, 10 | ✅ `charte-c4-colline-des-sages.jpg` |
| 5 | La Colline des Savants | Ateliers des ingénieurs | 9, 10 | ✅ v1 `charte-c5-colline-des-savants.jpg` (même remarque) |
| 6 | Le mage et l'ingénieure de Lugdon | Les deux inventeurs du Lumignon | 9, 10 | ✅ v2 `charte-c6-mage-et-ingenieure.jpg` |
| 7 | L'atelier du Lumignon (intérieur) | Lieu de l'invention | 10 | ✅ `charte-c7-atelier-du-lumignon.jpg` |
| 8 | Les explorateurs d'autrefois | Les tentatives ratées, vues de dos | 7 | ✅ `charte-c8-explorateurs-autrefois.jpg` |

Les fichiers sont dans `docs/illustrations/gemini/`.

Déjà disponibles (ne pas refaire) : les six peuples, le hibou bleu et le lynx de nuit
(`docs/illustrations/gemini/`).

Une fois ces éléments validés, l'étape suivante est **une image 16:9 par plan**, composée à partir
de ces références, puis animée.

---

## 1. Le grand Lumignon et le lumignon de poche
**Version 2** (corrige la v1 : le Lumignon avait trois pieds et on ne sentait pas sa taille). Joindre `humain-v1.jpg` pour le style et `charte-c1-lumignon.jpg` pour garder le dessin.
Illustration d'objet pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Fond neutre clair avec une légère brume nacrée. Pas de texte ni de logo. Format 16:9.
Planche de présentation du grand Lumignon. Garde exactement le dessin de la deuxième image jointe : globe de verre bombé tenu par des montants de laiton couverts de symboles bleu pâle lumineux, couronne d'engrenage dorée au sommet, flamme dorée au centre, bulle d'air scintillante autour. Corrections : le grand Lumignon n'a **aucun pied, aucune pointe, aucun support** ; son fond est une coupole de laiton arrondie et lisse, et il **flotte en l'air** à hauteur de tête, avec seulement quelques étincelles dorées qui tombent doucement sous lui et une ombre douce au sol, loin en dessous. Il est **grand, environ un mètre de haut, comme un tonneau**. Pour montrer l'échelle, au premier plan à droite, une main d'explorateur (gant de cuir, manche de manteau bleu-vert) tient le lumignon de poche de la deuxième image jointe (même dessin, même anneau, mêmes symboles bleus) : le grand Lumignon paraît environ dix fois plus grand. Ambiance merveilleuse, objet précieux et rassurant.

## 2. La Brume et la Lisière
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
La Lisière, à la fin du jour. Une route pavée sort d'une forêt de chênes et de fougères et s'arrête net au pied d'un immense mur de brume, haut comme une falaise, parfaitement immobile. La brume n'est pas grise : elle est nacrée et irisée, avec des reflets bleu ciel, rose et nacre, comme l'intérieur d'un coquillage, et une très légère lueur venue de l'intérieur. Les arbres disparaissent dedans à quelques pas, comme effacés. Au loin, à droite, des montagnes plongent dans la brume comme dans une mer. Lumière dorée et rasante du soir. Aucune créature, aucun personnage. Ambiance : mystère et émerveillement, pas de peur.

## 3. Lugdon, la cité des deux fleuves
**Version 2** (corrige la couleur des coupoles). Joindre `humain-v1.jpg` pour le style, `charte-c3-lugdon.jpg` pour garder le plan de la ville et `charte-c4-colline-des-sages.jpg` pour les coupoles.
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
Garde exactement la composition et le plan de la ville de la deuxième image jointe : vue aérienne au lever du soleil, deux fleuves qui se rejoignent autour d'une presqu'île de maisons en pierre claire aux toits de tuiles rouges, ponts de pierre, places et clochers ; à gauche la Colline des Sages couverte de jardins et de tours ; à droite la Colline des Savants avec ses ateliers aux verrières vert-de-gris, ses cheminées à vapeur blanche et ses grands engrenages dorés. Seule correction : sur la Colline des Sages, **toutes les coupoles sont bleu nuit, constellées de petites étoiles dorées, avec des nervures et une pointe dorées, exactement comme sur la troisième image jointe** (jamais bleu ciel uni). À l'horizon, au-delà des champs et des forêts, la ligne nacrée de la Brume. Ambiance chaleureuse, prospère, pleine d'espoir. Aucun monument réel reconnaissable.

## 4. La Colline des Sages
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
La Colline des Sages, à Lugdon, en plein jour. Une colline verte couverte de jardins en terrasses, d'escaliers de pierre et de fines tours élancées en pierre claire, coiffées de coupoles bleu nuit étoilées d'or. Des balcons fleuris, des bibliothèques aux grandes fenêtres en ogive. Autour des tours flottent de petites lumières magiques bleu pâle, comme des lucioles. En contrebas, le fleuve et, sur l'autre rive, on aperçoit au loin les ateliers et les cheminées de la Colline des Savants. Ambiance : savante, calme, mystérieuse et un peu fière.

## 5. La Colline des Savants
**Version 2** (corrige la couleur des coupoles au loin). Joindre `humain-v1.jpg` pour le style, `charte-c5-colline-des-savants.jpg` pour garder le décor et `charte-c4-colline-des-sages.jpg` pour les coupoles.
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
Garde exactement la composition de la deuxième image jointe : la Colline des Savants à Lugdon, en plein jour, ateliers en pierre claire aux grandes verrières arrondies vert-de-gris, grands engrenages dorés sur les façades, cheminées qui laissent échapper une vapeur blanche, petites grues mécaniques, passerelles et escaliers, enseignes en forme d'outils sans texte, toits de tuiles rouges. Seule correction : au loin, de l'autre côté du fleuve, la Colline des Sages a **des coupoles bleu nuit constellées de petites étoiles dorées, exactement comme sur la troisième image jointe** (jamais bleu ciel uni). Ambiance inventive, active, joyeuse.

## 6. Le mage de la Colline des Sages et l'ingénieure de la Colline des Savants
**Version 2** : la v1 était trop cliché (vieux sage, ingénieur à l'allure de nain). Ici, deux inventeurs jeunes, élégants et crédibles. Joindre `humain-v1.jpg` pour le style.
Illustration de personnages pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Deux personnages en pied, côte à côte, de trois quarts, à la même échelle et à peu près de la même taille, sur fond neutre clair avec une légère brume nacrée, ombre douce au sol. Pas de texte ni de logo. Format 16:9.
À gauche, le mage : un homme d'environ 35 ans, grand et élancé, peau brun foncé, cheveux noirs bouclés mi-longs retenus par un fin bandeau d'argent, barbe courte et soignée, regard vif et un peu fier. Sa tenue est celle d'un érudit d'un monde de légende, pas d'aujourd'hui : une longue robe de savant bleu indigo qui tombe jusqu'aux chevilles, aux manches amples doublées de soie bleu ciel, brodée sur l'ourlet et les manches de constellations et de symboles dorés ; par-dessus, une étole bleu nuit frangée d'or et une large ceinture d'étoffe nouée ; à la ceinture, un vieux livre relié de cuir tenu par une chaînette, un petit astrolabe de laiton et des rouleaux de parchemin ; aux pieds, des bottes souples de cuir brun. Pas de chemise à col, pas de pantalon visible, rien de moderne. Il ne porte ni chapeau pointu ni bâton, et n'a pas de barbe blanche. Au-dessus de sa main ouverte flotte un petit symbole lumineux bleu pâle, comme ceux gravés sur le Lumignon.
À droite, l'ingénieure : une femme d'environ 35 ans, grande et athlétique, aussi grande que le mage, peau claire semée de taches de rousseur, cheveux roux et bouclés relevés dans un foulard vert, sourire en coin. Elle porte une chemise aux manches retroussées sur des avant-bras tachés de graisse, un gilet de cuir sans manches, un pantalon de travail rentré dans des bottes, des gants de cuir glissés à la ceinture et une ceinture d'outils de laiton ; une paire de lunettes de protection pend à son cou. Elle tient un petit engrenage doré entre deux doigts.
Ils se regardent de côté, un peu rivaux mais curieux l'un de l'autre. Expressions intelligentes et bienveillantes. À éviter absolument : vieillard à longue barbe blanche, chapeau pointu, personnage petit et trapu, allure de nain, grosse barbe.

## 7. L'atelier du Lumignon
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
L'intérieur d'un grand atelier à moitié magique, à moitié mécanique, sous une verrière. D'un côté, des étagères de grimoires, des fioles colorées, des symboles bleus qui flottent dans l'air ; de l'autre, des établis couverts d'engrenages, d'outils de laiton, de plans dessinés. Au centre, sur un grand établi, une sphère de verre et de laiton (le cœur du futur Lumignon, même style que le grand Lumignon : cage de laiton ouvragée, symboles bleus gravés, petits engrenages dorés), d'où commence à naître une lumière dorée. Un peu de brume nacrée traîne au sol. Lumière chaude, poussière dorée dans les rayons. Pièce vide de personnages.

## 8. Les explorateurs d'autrefois
Illustration de scène pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe, avec une palette légèrement passée, comme une vieille gravure coloriée : peinture numérique douce, contours doux, textures légères. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
Il y a très longtemps, au pied du mur de brume nacrée de la Lisière. Trois explorateurs d'autrefois, vus de dos ou de trois quarts dos (on ne voit pas leurs visages), en vêtements anciens : capes de laine, bottes hautes, sacs de toile. L'un tient une torche enflammée, le deuxième un gros rouleau de corde attaché à sa taille, le troisième porte un masque de cuir simple remonté sur le front. Ils hésitent devant la brume, immobiles. Ambiance : courage et mélancolie, jamais effrayant.

**Version 1 retenue** (`charte-c8-explorateurs-autrefois.jpg`). Deux détails à surveiller dans les plans qui l'utilisent (7a, 7b) :
- le masque à long bec rappelle le médecin de peste et peut inquiéter un enfant ; si on la refait, préciser « un simple masque de cuir couvrant le nez et la bouche, sans bec » ;
- le sol est gravé de signes : cela suggère trop tôt la civilisation oubliée (une seule trace en mission 1). Si on la refait, préciser « sol de terre, d'herbe et de cailloux, sans aucun signe ni symbole gravé ».
