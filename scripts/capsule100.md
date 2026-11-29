# Capsule 100 · Agents d'analyse de données

Texte de la voix off (297 mots).

## Scène 1 · Accroche

Centième capsule ! Merci de nous suivre jusqu'ici. Pour fêter ça, une question métier : combien de clients avons-nous perdus ce trimestre, et pourquoi ? Un agent d'analyse de données peut aller de cette question jusqu'au graphique.

## Scène 2 · Comment il travaille

Voici comment il procède. Il comprend la question, puis trouve les tables utiles dans vos données. Il écrit du code ou une requête SQL, c'est-à-dire une instruction pour interroger une base, et l'exécute. Puis il produit tableaux et graphiques, et les commente.

## Scène 3 · Il itère quand il se trompe

Sa force : il itère. Si la requête échoue, il lit le message d'erreur et la corrige. Si le résultat paraît absurde, par exemple un chiffre d'affaires négatif, il revient en arrière et vérifie. Essayer, observer, corriger : c'est une boucle, comme un analyste qui tâtonne.

## Scène 4 · Les risques

Mais les risques sont réels. Que veut dire « client actif » ? Si la définition métier est ambiguë, l'agent en choisit une, sans forcément le dire. Une jointure fausse, c'est-à-dire un mauvais croisement de deux tables, peut dupliquer des lignes. Attention aussi aux conclusions hâtives : corrélation n'est pas causalité. Et certaines données sont sensibles.

## Scène 5 · Ce que ça change côté produit

Côté produit, prévoyez quatre parades. Une couche sémantique, c'est-à-dire un dictionnaire de définitions validées par le métier. Le code et les étapes affichés, pour pouvoir vérifier. Des droits en lecture seule sur les données. Et, pour toute décision importante, la validation d'un analyste.

## Scène 6 · Questions à poser au cadrage

Au cadrage, posez trois questions. Nos indicateurs clés ont-ils une définition validée ? Qui relit le code et les étapes de l'agent ? Quelles données lui sont interdites, ou masquées ?

## Scène 7 · À retenir

À retenir : l'agent va de la question métier au graphique, et se corrige en route. Fiabilisez-le avec des définitions validées, un code visible et des droits limités. Prochaine capsule : les agents asynchrones, qui travaillent pendant que vous faites autre chose.
