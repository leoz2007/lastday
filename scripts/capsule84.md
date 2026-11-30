# Capsule 84 · Le modèle qui exécute du code

Texte de la voix off (290 mots).

## Scène 1 · Accroche

Demandez à un modèle de multiplier deux grands nombres de tête : il peut se tromper, avec aplomb. Donnez-lui un outil pour exécuter du code : il calcule juste.

## Scène 2 · Pourquoi il calcule mal

Un LLM, un grand modèle de langage, produit le texte morceau par morceau. Il ne pose pas l'opération : il choisit le chiffre suivant le plus probable. Comme quelqu'un qui répond au jugé, sans poser la multiplication sur papier. Et en général, plus le nombre est long, plus le risque d'erreur grandit.

## Scène 3 · Écrire, exécuter, lire

Avec un outil d'exécution de code, le modèle écrit un petit programme, l'exécute dans un environnement isolé, appelé bac à sable, puis lit le résultat. Calculs exacts, analyse d'un fichier de ventes, graphiques, transformation de données : tout passe par le code. Le calcul est fait par la machine, pas deviné.

## Scène 4 · Il corrige son code

Et si le code échoue ? L'agent lit le message d'erreur, corrige son programme et relance. Par exemple, une colonne de dates au mauvais format : il le détecte, convertit les dates, puis recalcule. C'est une boucle : écrire, exécuter, lire, corriger.

## Scène 5 · Ce que ça change côté produit

Côté produit, trois garde-fous. Isolez l'environnement : pas d'accès au réseau, aucun secret, comme des mots de passe ou des clés. Journalisez le code exécuté, pour pouvoir le relire. Et vérifiez les résultats : un code juste peut répondre à une mauvaise question.

## Scène 6 · Questions à poser au cadrage

Au cadrage, posez trois questions. Quels calculs ou quels fichiers doivent passer par du code ? Notre environnement est-il vraiment isolé, sans réseau ni secrets ? Et qui vérifie les chiffres avant qu'ils ne partent ?

## Scène 7 · À retenir

À retenir : pour les chiffres, préférez un modèle qui calcule avec du code à un modèle qui devine. Isolez, journalisez, vérifiez. Prochaine capsule : les modèles multilingues, et pourquoi la qualité varie d'une langue à l'autre.
