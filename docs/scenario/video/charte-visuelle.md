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
| 1 | Le grand Lumignon et le lumignon de poche | Objet central du jeu, doit être identique partout | 10, 11, 15, 16 | ✅ `charte-c1-lumignon.jpg` |
| 2 | La Brume et la Lisière | Décor le plus présent ; le plan 1 validé donne déjà le ton | 1, 2, 3, 7, 16 | ✅ `charte-c2-lisiere.jpg` |
| 3 | Lugdon, vue d'ensemble | La ville doit garder la même forme d'un plan à l'autre | 8, 12, 13 | ✅ `charte-c3-lugdon.jpg` |
| 4 | La Colline des Sages | Tours des mages | 9, 10 | ✅ `charte-c4-colline-des-sages.jpg` |
| 5 | La Colline des Savants | Ateliers des ingénieurs | 9, 10 | ✅ `charte-c5-colline-des-savants.jpg` |
| 6 | Une mage et un ingénieur de Lugdon | Les deux inventeurs du Lumignon | 9, 10 | à faire |
| 7 | L'atelier du Lumignon (intérieur) | Lieu de l'invention | 10 | à faire |
| 8 | Les explorateurs d'autrefois | Les tentatives ratées, vues de dos | 7 | à faire |

Les fichiers sont dans `docs/illustrations/gemini/`.

Déjà disponibles (ne pas refaire) : les six peuples, le hibou bleu et le lynx de nuit
(`docs/illustrations/gemini/`).

Une fois ces éléments validés, l'étape suivante est **une image 16:9 par plan**, composée à partir
de ces références, puis animée.

---

## 1. Le grand Lumignon et le lumignon de poche
Illustration d'objet pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Fond neutre clair avec une légère brume nacrée. Pas de texte ni de logo. Format 16:9.
Planche de présentation de deux objets côte à côte. À gauche, en grand : le grand Lumignon, une lanterne magique de la taille d'un tonneau qui flotte seule dans les airs, sans chaîne ni support. Il est né de l'alliance des mages et des ingénieurs, et cela se voit : une cage de laiton ouvragé, ronde et ventrue, avec de grands panneaux de verre légèrement bombés ; au sommet, une petite couronne d'engrenages dorés qui tournent lentement ; sur les montants, de fins symboles magiques gravés qui brillent d'un bleu pâle ; au centre, une flamme de lumière dorée, douce et chaude, presque vivante, entourée d'un léger halo. Sous la lanterne, trois petites ailettes de laiton et quelques étincelles dorées montrent qu'elle flotte. Autour d'elle, l'air scintille et la brume s'écarte en formant une bulle claire. À droite, plus petit, à la même échelle qu'une main : le lumignon de poche, la lanterne-balise que portent tous les Explorateurs, en laiton et verre, avec une poignée en anneau, la même flamme dorée, et les mêmes symboles bleus en plus discret, pour qu'on voie qu'il est de la même famille que le grand Lumignon. Ambiance merveilleuse, objet précieux et rassurant.

## 2. La Brume et la Lisière
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
La Lisière, à la fin du jour. Une route pavée sort d'une forêt de chênes et de fougères et s'arrête net au pied d'un immense mur de brume, haut comme une falaise, parfaitement immobile. La brume n'est pas grise : elle est nacrée et irisée, avec des reflets bleu ciel, rose et nacre, comme l'intérieur d'un coquillage, et une très légère lueur venue de l'intérieur. Les arbres disparaissent dedans à quelques pas, comme effacés. Au loin, à droite, des montagnes plongent dans la brume comme dans une mer. Lumière dorée et rasante du soir. Aucune créature, aucun personnage. Ambiance : mystère et émerveillement, pas de peur.

## 3. Lugdon, la cité des deux fleuves
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
Vue aérienne au lever du soleil d'une grande cité fantasy, inspirée d'une ville européenne ancienne mais imaginaire. Deux fleuves se rejoignent au centre de l'image : l'un large et calme, vert-bleu, l'autre plus vif. Entre eux, une presqu'île de maisons en pierre claire aux toits de tuiles rouges, des places, des ponts de pierre, des clochers. Sur la rive gauche, une colline couverte de jardins et de fines tours aux coupoles bleues (la Colline des Sages). Sur la rive droite, en face, une colline en pente couverte d'ateliers aux grandes verrières, de cheminées qui fument doucement d'une vapeur blanche et de roues d'engrenages en laiton (la Colline des Savants). Les deux collines se font face par-dessus les fleuves. À l'horizon, au-delà des champs et des forêts, on devine la ligne nacrée de la Brume. Ambiance : chaleureuse, prospère, pleine d'espoir. Aucun monument réel reconnaissable.

## 4. La Colline des Sages
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
La Colline des Sages, à Lugdon, en plein jour. Une colline verte couverte de jardins en terrasses, d'escaliers de pierre et de fines tours élancées en pierre claire, coiffées de coupoles bleu nuit étoilées d'or. Des balcons fleuris, des bibliothèques aux grandes fenêtres en ogive. Autour des tours flottent de petites lumières magiques bleu pâle, comme des lucioles. En contrebas, le fleuve et, sur l'autre rive, on aperçoit au loin les ateliers et les cheminées de la Colline des Savants. Ambiance : savante, calme, mystérieuse et un peu fière.

## 5. La Colline des Savants
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
La Colline des Savants, à Lugdon, en plein jour. Une colline en pente couverte d'ateliers en brique et pierre claire, aux grandes verrières, reliés par des passerelles et des escaliers. De grandes roues d'engrenages en laiton tournent sur les façades, des cheminées laissent échapper une vapeur blanche, de petites grues mécaniques soulèvent des caisses. Des toits de tuiles rouges, des enseignes en forme d'outils (sans texte). En contrebas, le fleuve et, sur l'autre rive, on aperçoit au loin les tours aux coupoles bleues de la Colline des Sages. Ambiance : inventive, active, joyeuse.

## 6. Une mage de la Colline des Sages et un ingénieur de la Colline des Savants
Illustration de personnages pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Deux personnages en pied, côte à côte, de trois quarts, sur fond neutre clair avec une légère brume nacrée, ombre douce au sol. Pas de texte ni de logo. Format 16:9.
À gauche, une mage d'environ 50 ans, grande et digne, cheveux gris argent relevés en chignon, longue robe indigo brodée de petites étoiles dorées, étole bleu nuit, petites lunettes rondes, un livre épais sous le bras et une baguette de bois clair ; autour de sa main flotte une petite lumière bleu pâle. À droite, un ingénieur d'environ 40 ans, trapu et souriant, barbe rousse courte, tablier de cuir couvert de poches d'outils, chemise aux manches retroussées, lunettes de protection en laiton remontées sur le front, une clé à molette à la ceinture et un petit engrenage doré dans la main. Ils se regardent de côté, un peu méfiants mais curieux l'un de l'autre. Expressions bienveillantes, pas méchantes.

## 7. L'atelier du Lumignon
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
L'intérieur d'un grand atelier à moitié magique, à moitié mécanique, sous une verrière. D'un côté, des étagères de grimoires, des fioles colorées, des symboles bleus qui flottent dans l'air ; de l'autre, des établis couverts d'engrenages, d'outils de laiton, de plans dessinés. Au centre, sur un grand établi, une sphère de verre et de laiton (le cœur du futur Lumignon, même style que le grand Lumignon : cage de laiton ouvragée, symboles bleus gravés, petits engrenages dorés), d'où commence à naître une lumière dorée. Un peu de brume nacrée traîne au sol. Lumière chaude, poussière dorée dans les rayons. Pièce vide de personnages.

## 8. Les explorateurs d'autrefois
Illustration de scène pour un jeu de société fantasy familial (dès 10 ans). Reprends exactement le style de l'image de référence jointe, avec une palette légèrement passée, comme une vieille gravure coloriée : peinture numérique douce, contours doux, textures légères. Image de référence uniquement pour le style, ne reproduis aucun personnage. Pas de texte ni de logo. Format 16:9.
Il y a très longtemps, au pied du mur de brume nacrée de la Lisière. Trois explorateurs d'autrefois, vus de dos ou de trois quarts dos (on ne voit pas leurs visages), en vêtements anciens : capes de laine, bottes hautes, sacs de toile. L'un tient une torche enflammée, le deuxième un gros rouleau de corde attaché à sa taille, le troisième porte un masque de cuir simple remonté sur le front. Ils hésitent devant la brume, immobiles. Ambiance : courage et mélancolie, jamais effrayant.
