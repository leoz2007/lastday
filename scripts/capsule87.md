# Capsule 87 · Empoisonnement des données

Texte de la voix off (287 mots).

## Scène 1 · Accroche

Un seul document modifié peut parfois suffire à fausser un assistant. C'est l'empoisonnement des données : glisser des données malveillantes là où le modèle apprend, ou là où il va chercher ses réponses.

## Scène 2 · Trois cibles

Il y a trois cibles. L'entraînement, sur de très grands volumes de données collectées. Le fine-tuning, c'est-à-dire l'ajustement du modèle sur vos propres exemples. Et la base documentaire d'un RAG, la recherche augmentée, que l'assistant lit avant de répondre. C'est comme falsifier le manuel plutôt que le professeur.

## Scène 3 · Deux effets recherchés

L'effet recherché varie. Une fausse information, répétée avec assurance : par exemple, un faux numéro de support. Ou un comportement déclenché par un mot précis, invisible le reste du temps. L'attaquant n'a pas besoin de casser le modèle : il lui suffit de le nourrir.

## Scène 4 · Le RAG, la cible la plus exposée

Le RAG est souvent le plus exposé, car l'assistant fait confiance à ce qu'il trouve dans la base. Si quelqu'un modifie une page du wiki interne, la réponse change dès la prochaine question. Pas besoin de réentraîner quoi que ce soit.

## Scène 5 · Ce que ça change côté produit

Côté produit, protégez l'entrée. Contrôlez les sources, et qui peut écrire dans la base. Gardez la traçabilité de chaque document : origine, auteur, date. Faites relire les données de fine-tuning. Puis testez le comportement, et surveillez les réponses en production pour repérer une dérive.

## Scène 6 · Questions à poser au cadrage

Au cadrage, posez trois questions. Qui peut ajouter ou modifier un document dans la base ? Peut-on retrouver la source de chaque réponse ? Et qui relit les données de fine-tuning avant l'entraînement ?

## Scène 7 · À retenir

À retenir : ce que le modèle apprend ou lit peut être piégé. Contrôlez qui écrit dans vos données, tracez chaque document, puis testez et surveillez le comportement. Prochaine capsule : les jailbreaks, quand on tente de contourner les règles du modèle.
