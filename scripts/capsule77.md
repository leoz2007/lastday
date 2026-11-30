# Capsule 77 · Long contexte ou RAG

Texte de la voix off (296 mots).

## Scène 1 · Accroche

Les fenêtres de contexte, la quantité de texte qu'un modèle lit en une fois, s'agrandissent. Alors, pourquoi ne pas tout envoyer au modèle, et oublier le RAG, qui va chercher les seuls passages utiles ? La tentation est forte. La réponse est plus nuancée.

## Scène 2 · Les atouts du long contexte

Le long contexte a de vrais atouts. C'est simple : pas d'index à construire ni à maintenir. Et le modèle a une vue d'ensemble. Pour comparer deux versions d'un contrat, il lit tout, d'un bout à l'autre.

## Scène 3 · Les limites du long contexte

Mais il a des limites. Chaque appel renvoie tout le texte : coût et délai, à chaque question. Une information au milieu d'un long texte peut être moins bien prise en compte, comme une aiguille dans une botte de foin. Et le volume de vos données finit souvent par dépasser la fenêtre.

## Scène 4 · Pourquoi le RAG reste utile

Le RAG reste utile, pour trois raisons. Les grands corpus, comme toute une base documentaire. La fraîcheur : quand un document change, on met à jour l'index, sans rien reconstruire d'autre. Et les droits : on ne récupère que ce que l'utilisateur a le droit de voir.

## Scène 5 · Ce que ça change côté produit

Côté produit, on combine souvent les deux. Le RAG sélectionne quelques documents pertinents, puis le long contexte les lit en entier, au lieu de petits extraits. Comme un documentaliste qui choisit les dossiers, et un expert qui les lit.

## Scène 6 · Questions à poser au cadrage

Au cadrage, posez trois questions. Quel volume de documents, et à quel rythme change-t-il ? Qui a le droit de voir quoi ? Et qu'en disent nos evals, nos tests de qualité, sur les deux options ?

## Scène 7 · À retenir

À retenir : le long contexte simplifie, le RAG passe à l'échelle et respecte les droits. Souvent, on combine, et on tranche en mesurant sur ses evals. Prochaine capsule : la fusion de modèles, combiner plusieurs modèles en un seul.
