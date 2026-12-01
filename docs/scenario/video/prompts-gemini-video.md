# Vidéo d'introduction — prompts Gemini, prêts à copier-coller

Pour chaque plan :

1. **Image de départ** : dans Gemini (image), joindre les images listées dans « À joindre »
   (toutes dans `docs/illustrations/gemini/`), puis copier-coller **tout** le bloc « Prompt image ».
   Quand il est indiqué « image de départ = … directement », pas d'image à générer.
2. **Vidéo** : dans Gemini (vidéo à partir d'une image), joindre l'image de départ, puis
   copier-coller **tout** le bloc « Prompt vidéo ». Un clip dure environ 8 s ; le montage coupe ou
   ralentit tout seul pour le caler sur la narration (`montage.py`).
3. Enregistrer le clip sous le nom indiqué et le déposer dans `docs/scenario/video/clips/`.

Les prompts vidéo sont en anglais : Veo suit mieux les indications de caméra en anglais.
Le plan 14 (les six peuples) est déjà fait avec Kling et n'a pas de prompt ici.

| Plan | Fichier | Moment de la narration | Durée utile |
|---|---|---|---|
| 01 | `p01.mp4` | « Les Brumes ont toujours été là. » | 4,4 s |
| 02 | `p02.mp4` | « Bien avant les premières cités… » | 7,5 s |
| 03 | `p03.mp4` | « Elles ne s'avancent pas… » | 9,3 s |
| 04 | `p04.mp4` | « D'où viennent-elles ? … » | 6,2 s |
| 05 | `p05.mp4` | « Les peuples ont tout conquis… » | 10,4 s |
| 06 | `p06.mp4` | « … des pages blanches sur toutes les cartes. » | 3,9 s |
| 07a / 07b | `p07a.mp4`, `p07b.mp4` | « Pendant des siècles, on a essayé… » | 5,9 s + 5,9 s |
| 08 | `p08.mp4` | « Puis vint Lugdon… » | 3,4 s |
| 09a / 09b | `p09a.mp4`, `p09b.mp4` | « Sur la Colline des Sages… » | 6 s + 6 s |
| 10a / 10b | `p10a.mp4`, `p10b.mp4` | « Un jour, pour la première fois… » | 7,2 s + 7,2 s |
| 11 | `p11.mp4` | « Ils l'ont appelée le Lumignon. » | 2,9 s |
| 12 | `p12.mp4` | « Cette nuit-là, les cloches… » | 6,2 s |
| 13 | `p13.mp4` | « Dès le lendemain, des messagers… » | 10,1 s |
| 14 | `p14-*.mp4` | « Pas des soldats… » | ✅ déjà fait (Kling, 6 peuples) |
| 15 | `p15.mp4` | « Beaucoup se sont présentés… » | 6,5 s |
| 16a / 16b | `p16a.mp4`, `p16b.mp4` | « Les jours suivants… ce soir. » | 10,5 s + 10,5 s |

---

## Plan 01 — La mer de brume
**À joindre** : `humain-v1.jpg`, `charte-c2-lisiere.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Vue d'en haut, à l'aube, d'une mer de brume nacrée et irisée qui s'étend jusqu'à l'horizon, parfaitement immobile : la même brume que sur la référence de la Lisière, avec ses reflets bleu ciel, rose et nacre. Quelques sommets de montagnes sombres et la cime de quelques grands arbres en dépassent, comme des îles. Ciel d'aube doux, rose et doré, lumière chaude et rasante. Aucun personnage, aucune construction. Ambiance calme, immense, émerveillée.
```

**Prompt vidéo** (fichier `p01.mp4`) :
```text
The image starts from a soft fade from black. Slow, smooth forward glide high above the endless sea of pearly mist; the mist barely moves, just a faint shimmer of pink and sky-blue glints rolling across its surface; the dawn light grows warmer. The camera then settles. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 02 — Les vallées sous la brume
**À joindre** : `humain-v1.jpg`, `charte-c2-lisiere.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Vue aérienne à l'aube, très haut au-dessus de vastes vallées entièrement remplies d'une mer de brume nacrée, la même brume que sur la référence de la Lisière. Seuls émergent quelques sommets de montagnes et la cime de grands arbres, comme des îles. Ciel d'aube rose et doré, quelques oiseaux minuscules au loin.
```

**Prompt vidéo** (fichier `p02.mp4`) :
```text
Slow lateral aerial glide high above the sea of mist, moving from left to right. The mist rolls very slowly like a calm ocean, a few wisps curl around the emerging peaks. A small flock of distant birds crosses the sky. The dawn light slowly warms. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 03 — Le mur de brume
**Image de départ** = `charte-c2-lisiere.jpg` directement (rien à générer).

**Prompt vidéo** (fichier `p03.mp4`) :
```text
Slow, steady push-in at ground level toward the towering wall of mist. The wall itself stays perfectly still, only a faint inner shimmer moves across it. Ferns tremble slightly in a light breeze, dew drops sparkle, a few leaves drift down. Evening golden light. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 04 — Les légendes
**À joindre** : `humain-v1.jpg`, `charte-c2-lisiere.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Le cabinet d'un savant éclairé à la bougie. Sur une longue table et au mur, côte à côte : un fragment de fresque peinte sur pierre, une tapisserie brodée colorée et une carte du ciel gravée dans le bronze. Chacune représente la brume nacrée à sa façon (une vague, un dragon de brume endormi, une spirale d'étoiles). Rayon de lumière dorée, poussière qui flotte. Aucun texte lisible.
```

**Prompt vidéo** (fichier `p04.mp4`) :
```text
Slow lateral dolly from left to right past the fresco, then the tapestry, then the star chart. Candle flames flicker softly, golden dust motes float in the light beam, the tapestry moves very slightly as if touched by a draft. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 05 — Les peuples ont tout conquis
**À joindre** : `humain-v1.jpg`, `oiseau-v2.jpg`, `astreen-v2.jpg`, `charte-c2-lisiere.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Grand panorama fantasy. Au premier plan à gauche, de grands voiliers aux voiles blanches sur une mer bleue étincelante. Au centre, sur des pics rocheux, des maisons-nids rondes en bois et en plumes, d'où plane une silhouette ailée rousse (le peuple-oiseau de la référence, vu de loin). À droite, sur un sommet enneigé, un observatoire d'argent à coupole sous un ciel crépusculaire étoilé. Tout au fond, sur toute la largeur de l'horizon, la mer de brume nacrée.
```

**Prompt vidéo** (fichier `p05.mp4`) :
```text
Slow pan from left to right across the panorama. The sails of the ships fill with wind, the russet winged figure glides between the nest-houses, stars twinkle above the silver observatory. The distant sea of mist stays calm on the horizon. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 06 — Les pages blanches
**À joindre** : `humain-v1.jpg`, `charte-c1-lumignon.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Vue de dessus d'une vieille carte en parchemin dépliée sur une table en bois : rivières, petites villes, forêts et montagnes dessinées à l'encre brune et à l'aquarelle, et au milieu de grandes zones blanches, totalement vides, aux bords flous comme de la brume. Un lumignon de poche (celui de la référence) posé dans un coin éclaire la carte. Aucun texte lisible.
```

**Prompt vidéo** (fichier `p06.mp4`) :
```text
Slow top-down push-in toward the large blank white areas of the map. The warm glow of the pocket lantern flickers gently across the parchment. Nothing else moves. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 07a — Les essais d'autrefois
**Image de départ** = `charte-c8-explorateurs-autrefois.jpg` directement (rien à générer).

**Prompt vidéo** (fichier `p07a.mp4`) :
```text
The three old-time explorers stand still, seen from behind. The one holding the torch slowly reaches forward and pushes the burning torch into the wall of mist; inside the mist the flame gently shrinks to a small faint glow. Their capes move slightly in the wind. Hushed, melancholic, never scary. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 07b — La corde qui revient
**À joindre** : `humain-v1.jpg`, `charte-c2-lisiere.jpg`, `charte-c8-explorateurs-autrefois.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Gros plan, à ras de l'herbe, au pied du mur de brume de la Lisière : une longue corde (la même que celle de l'explorateur d'autrefois) sort de la brume et traîne sur l'herbe. Palette légèrement passée, comme une vieille gravure coloriée. Personne à l'image.
```

**Prompt vidéo** (fichier `p07b.mp4`) :
```text
The rope slowly slides back out of the mist across the grass, until its frayed, empty end comes out and comes to rest. Thin wisps of mist curl around it. Static low camera. Quiet and melancholic, not scary. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 08 — Lugdon
**Image de départ** = `charte-c3-lugdon.jpg` directement (rien à générer).
Sur C3, les coupoles des Sages sont bleu ciel ; si l'écart avec C4 se voit trop, refaire d'abord C3 avec son prompt v2.

**Prompt vidéo** (fichier `p08.mp4`) :
```text
Slow aerial descent toward the meeting point of the two rivers. Small boats glide on the water, birds fly over the red roofs, a thin white steam rises from the workshops' hill, the morning light grows warmer. The city layout stays exactly the same. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 09a — La Colline des Sages
**À joindre** : `humain-v1.jpg`, `charte-c4-colline-des-sages.jpg`, `charte-c6-mage-et-ingenieure.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
La Colline des Sages de la référence. Sur un balcon fleuri d'une tour à coupole bleu nuit étoilée d'or, le mage de la référence (même visage, même robe de savant indigo), vu de trois quarts dos, bras croisés, regarde au loin, par-dessus le fleuve, la Colline des Savants et ses cheminées.
```

**Prompt vidéo** (fichier `p09a.mp4`) :
```text
Slow orbit around the balcony, ending behind the mage as he looks across the river at the far hill. Small glowing blue butterflies of light drift around the towers, his long indigo scholar robe and stole move in the breeze. He lifts his chin slightly, proud. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 09b — La Colline des Savants
**À joindre** : `humain-v1.jpg`, `charte-c5-colline-des-savants.jpg`, `charte-c6-mage-et-ingenieure.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
La Colline des Savants de la référence. Sur une terrasse d'atelier, l'ingénieure de la référence (même visage, cheveux roux dans un foulard vert, gilet de cuir, ceinture d'outils), vue de trois quarts dos, poings sur les hanches, regarde au loin, par-dessus le fleuve, la Colline des Sages et ses coupoles bleu nuit étoilées d'or.
```

**Prompt vidéo** (fichier `p09b.mp4`) :
```text
Slow orbit around the terrace, ending behind the engineer as she looks across the river at the far hill. Brass gears turn on the facades, chimneys puff white steam, a small crane lifts a crate. She shakes her head slightly with a skeptical half-smile and tucks a red curl back under her scarf. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 10a — L'invention du Lumignon
**À joindre** : `humain-v1.jpg`, `charte-c1-lumignon.jpg`, `charte-c6-mage-et-ingenieure.jpg`, `charte-c7-atelier-du-lumignon.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
L'atelier de la référence. Au centre, le mage et l'ingénieure de la référence (mêmes visages, mêmes tenues), côte à côte, penchés ensemble au-dessus de la sphère de verre et de laiton posée sur l'établi (même dessin que le Lumignon). Leurs visages sont attentifs, éclairés par en dessous. La sphère est encore éteinte, avec juste une petite étincelle dorée au centre.
```

**Prompt vidéo** (fichier `p10a.mp4`) :
```text
Slow push-in on the sphere. A warm golden light ignites inside it and slowly grows; the air around begins to sparkle with tiny golden motes; the faces of the mage and the engineer light up with wonder, they glance at each other and smile. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 10b — On voit, et on respire
**À joindre** : `humain-v1.jpg`, `charte-c1-lumignon.jpg`, `charte-c7-atelier-du-lumignon.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
L'atelier de la référence, plus large, rempli d'une brume nacrée qui traîne. Au centre, le Lumignon (même dessin que la référence) brille d'une lumière dorée et a dégagé autour de lui une grande bulle d'air clair et scintillant, où les couleurs de l'atelier sont vives.
```

**Prompt vidéo** (fichier `p10b.mp4`) :
```text
Slow pull-back revealing the room. The golden light spreads like a soft wave, pushing the pearly mist back and widening the bubble of clear, shimmering air. Golden motes swirl gently. The colors of the room come alive in the light. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 11 — Le Lumignon
**À joindre** : `humain-v1.jpg`, `charte-c1-lumignon.jpg`, `charte-c3-lugdon.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Une place de Lugdon au crépuscule (mêmes maisons de pierre claire et toits rouges que la référence). Une foule émerveillée, vue de dos, lève les bras vers le grand Lumignon de la référence (même dessin exact), qui flotte juste au-dessus des têtes et commence à monter. Sa lumière dorée éclaire les façades.
```

**Prompt vidéo** (fichier `p11.mp4`) :
```text
The great Lumignon rises slowly and floats higher above the crowd; the camera tilts up to follow it. Its small golden gears turn, the blue symbols glow, golden sparks drift down. The crowd raises their arms in wonder. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 12 — Les cloches sonnent
**À joindre** : `humain-v1.jpg`, `charte-c3-lugdon.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Lugdon de nuit (même ville que la référence), vue depuis le fleuve entre les deux rives. Dans les clochers des deux côtés, de grandes cloches de bronze. Des gens sortent dans les rues et sur les ponts, la lumière chaude des portes ouvertes se répand sur les pavés. Ciel bleu profond étoilé qui se reflète dans les fleuves. Pas de bougies aux fenêtres, pas de feux d'artifice.
```

**Prompt vidéo** (fichier `p12.mp4`) :
```text
The bronze bells start swinging in the bell towers on both banks. Joyful people pour out onto the streets and the bridges, some waving. Slow glide along the river between the two banks. Stars shimmer in the water. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 13 — Les messagers partent
**À joindre** : `humain-v1.jpg`, `charte-c3-lugdon.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Tôt le matin, la grande porte de Lugdon (même pierre claire, mêmes toits rouges que la référence). Des messagers à cheval, sacoches en bandoulière et petits fanions, franchissent la porte. Devant eux, plusieurs routes partent dans des directions différentes à travers les collines vertes. Au fond, sur le fleuve, un grand voilier quitte le port.
```

**Prompt vidéo** (fichier `p13.mp4`) :
```text
The messengers gallop out through the gate and split onto the different roads. In the background the tall ship unfurls its sails and leaves the port. Slow crane up and back revealing the roads spreading across the hills. Fresh morning light. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 15 — Vous en faites partie
**À joindre** : `humain-v1.jpg`, `familier-hibou-v2.jpg`, `charte-c1-lumignon.jpg`, et 3 peuples au choix (`mah-v2.jpg`, `loutre-v2.jpg`, `astreen-v2.jpg` par exemple).

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Une grande salle de pierre aux hautes fenêtres, pleine de volontaires de tous les peuples, un peu flous. Au premier plan, vu de dos, un petit groupe mêlé d'Explorateurs (silhouettes et vêtements reconnaissables des références, sans voir les visages), chacun tenant un lumignon de poche allumé. Sur l'épaule de l'un d'eux, le hibou bleu de la référence, tourné vers nous.
```

**Prompt vidéo** (fichier `p15.mp4`) :
```text
Slow forward glide through the blurred crowd, settling just behind the small group. The pocket lanterns glow warm gold. The little blue owl on the shoulder turns its head toward the camera and blinks its big silver eyes. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 16a — L'apprentissage
**À joindre** : `humain-v1.jpg`, `familier-lynx-v1.jpg`, `charte-c1-lumignon.jpg`.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
Une cour d'entraînement ensoleillée à l'heure dorée. Au fond, des Explorateurs vus de dos déroulent une carte vierge sur une table et allument des lumignons de poche (même dessin que la référence). Au premier plan, le lynx de nuit de la référence (pelage gris-bleu tacheté d'argent) marche dans la cour.
```

**Prompt vidéo** (fichier `p16a.mp4`) :
```text
The lynx walks across the courtyard, then suddenly stops and pricks up its tufted ears, alert, looking off screen. In the background an explorer lights a pocket lantern. Slow lateral pan following the lynx, then settles on it. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```

## Plan 16b — Le départ est pour ce soir
**À joindre** : `humain-v1.jpg`, `charte-c1-lumignon.jpg`, `charte-c2-lisiere.jpg`, et 3 peuples au choix.

**Prompt image** :
```text
Illustration de décor pour un jeu de société fantasy familial (dès 10 ans), format 16:9. Reprends exactement le style des images de référence jointes : peinture numérique lumineuse et colorée, contours doux, textures légères, rendu proche des illustrations de jeux de plateau modernes. Garde exactement le dessin des lieux, objets et personnages des références. Brume nacrée et irisée (reflets bleu ciel, rose, nacre), jamais de brouillard noir ; lumière dorée et chaude. Sur la Colline des Sages, les coupoles sont toujours bleu nuit constellées d'étoiles dorées. Le grand Lumignon flotte toujours, sans pied ni support. Pas de texte, pas de logo.
La Lisière de la référence au crépuscule. Devant le mur de brume, un petit groupe d'Explorateurs vus de dos (silhouettes des références), chacun avec son lumignon de poche allumé. Au-dessus d'eux, le grand Lumignon de la référence (même dessin exact), encore éteint. Plus loin derrière, une foule attend sur la route pavée.
```

**Prompt vidéo** (fichier `p16b.mp4`) :
```text
The great Lumignon lights up with a warm golden glow and slowly rises above the group; its light pushes the mist back a little. The explorers raise their pocket lanterns. Slow pull-back and rise, then the image gently dims toward darkness. Keep exactly the painted style, colors, characters and design of the start image; do not add new characters or objects. Slow, smooth, cinematic motion, one single continuous shot, no cuts. No text, letters or subtitles on screen. Gentle ambient sound only, no music, no voices.
```
