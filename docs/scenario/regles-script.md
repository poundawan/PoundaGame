# Règles d'écriture des scripts (document commun)

Ce document est la référence pour tous les scripts (introduction, mission 1, mission 2…). Chaque conversation de script le relit avant d'écrire et ne le modifie pas : seule la conversation « Règles des scripts » le fait évoluer.

## Public et ton
- Jeu de société coopératif familial, dès 10 ans, joué avec une application qui fait le maître du jeu et lit les textes à voix haute.
- Émerveillement et aventure d'abord, avec des moments de tension. Lumineux, jamais gore ni effrayant pour un enfant.
- Phrases courtes et claires, faciles à lire à voix haute. Un texte d'arrivée de tuile fait environ 80 à 120 mots.
- On s'adresse aux joueurs en « vous ». Depuis le recentrage à deux (2026-12-08, voir `docs/duo.md`), les textes sont écrits pour un **binôme** : « Vous êtes deux », avec des choix à deux voix (« l'un de vous… l'autre… »). On ne nomme jamais les héros, leur race ou leur classe : les textes doivent marcher pour toute paire d'Explorateurs. Les familiers marchent avec eux et peuvent être évoqués.

## Vocabulaire fixé
- **Le Voile** : une brume naturelle. Il en existe plusieurs, comme il existe plusieurs mers. Ne jamais dire « brume vivante ».
- **Les Explorateurs** : les héros (pas « Passeurs »).
- **Le grand Lumignon** : la lanterne magique commune qui flotte au-dessus du groupe ; **le lumignon de poche** : la petite balise de chaque héros.
- **Lugdon** : la cité des deux fleuves, inspirée de Lyon sans la citer. Colline des Sages (les mages) et Colline des Savants (les ingénieurs). Pas de référence à la Fête des Lumières ni aux soyeux.
- **La Lisière** : l'entrée du Voile le plus proche de Lugdon (mission 1).
- **La Brume** : le rôle adverse (créatures et événements), joué par l'appli ; un joueur peut la tenir en variante. Voir `docs/brume.md`.
- Les noms provisoires (Rempart, Passe-Ombre, les petits êtres de lumière) seront renommés plus tard : les éviter dans les textes lus quand c'est possible. Le peuple-oiseau et les Loutres sont gardés pour une extension : ne pas les mentionner dans les missions du jeu de base.

## Univers et cohérence
- Faune et flore d'inspiration européenne (forêts, ruisseaux, saules, champignons, blaireau, crapaud…). Un peuple venu d'ailleurs : les **Mah**, venus d'un continent d'inspiration perse, seule terre d'une épice rouge et rare qui teinte leur peau d'orange safran ; l'héroïne mah est une exilée.
- Familiers (faune européenne du Voile) : Salamandre de cendre, Hibou bleu, Lynx de nuit, Hermine des brumes, Hérisson de pierre, Loir des songes.
- Les Astréens qui explorent le Voile sont des parias de leur peuple.
- Une civilisation oubliée existe sous le Voile, mais on la révèle très lentement : en mission 1, une seule trace discrète (la porte scellée et la borne du Chaos de pierres).
- Pas d'explication officielle de l'origine du Voile : chaque peuple a ses légendes.

## Construction d'un script de mission
Chaque mission a son fichier `docs/scenario/missionN.md` avec, dans cet ordre :
1. Le but de la mission en une phrase (ce que Lugdon attend des Explorateurs).
2. L'introduction lue par l'application.
3. Un texte d'arrivée par tuile. Chaque texte glisse des indices sans les expliquer : point de fouille, passage secret, danger, créature. La liste des indices est notée à part, pour l'application.
4. Les textes de fouille et de découverte (objets, messages, traces).
5. Les événements de la Brume en exploration (si la mission en a).
6. La fin : victoire, défaite, et l'ouverture vers la mission suivante.
7. Les objectifs secondaires ou le rapport de mission, avec leur récompense en XP.

## Règles de jeu à respecter
- Les textes ne contredisent jamais les règles figées de la bible (onglet Règles), `docs/concept.md`, `docs/brume.md` ni le tableau des tuiles.
- Les secrets (trésors cachés, raccourcis, passages secrets) ne sont jamais imprimés sur les tuiles : c'est l'application qui les révèle. Ils sont ouverts à tous les héros (fouille, test d'Instinct) ; un texte ne doit pas supposer la présence d'un Astréen ou d'un Marqué.
- Peu de créatures par rencontre, chacune plus dangereuse : pas d'essaim de plus de 3 créatures à deux héros.
- Toute nouvelle créature, tout nouvel objet ou toute nouvelle règle inventés dans un script sont signalés à la fin du fichier, dans une section « À valider », pour être ajoutés à la bible et équilibrés par simulation.

## Fil rouge de la campagne (à compléter)
- Mission 1, la Lisière : reconnaissance pour préparer le premier avant-poste dans le Voile. Origine de la lueur dorée : le Lumivore.
- Mission 2 : construction ou défense du premier avant-poste (à écrire).
- Suite : à définir dans la conversation « Règles des scripts ».
