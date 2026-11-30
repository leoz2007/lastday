# Capsule 92 · Mémorisation

Texte de la voix off (295 mots).

## Scène 1 · Accroche

Un modèle peut réciter mot pour mot une phrase lue pendant son entraînement. Un paragraphe de livre, un numéro de téléphone, ou une clé secrète oubliée dans du code public. C'est la mémorisation, et elle peut fuiter.

## Scène 2 · Apprendre des règles, ou par cœur

Un modèle apprend surtout des régularités, comme un élève qui comprend la grammaire. Mais certains passages finissent appris par cœur, comme une chanson entendue en boucle à la radio. Plus un texte est répété dans les données, plus le risque augmente.

## Scène 3 · Trois passages à risque

Trois types de passages posent problème. Un texte protégé par le droit d'auteur, restitué presque à l'identique. Une donnée personnelle, comme un nom associé à un numéro de téléphone. Et un secret, par exemple un mot de passe, laissé par erreur dans un dépôt de code public.

## Scène 4 · Le risque du fine-tuning

Le risque grandit avec le fine-tuning, c'est-à-dire un entraînement complémentaire sur vos propres données. Par exemple, des tickets de support qui contiennent des noms de clients. Le jeu est petit, chaque exemple est vu plusieurs fois : le modèle peut les ressortir devant un autre utilisateur.

## Scène 5 · Ce que ça change côté produit

Côté produit, agissez avant et après l'entraînement. Avant : nettoyez et dédoublonnez les données, puis retirez les secrets et les données personnelles. Après : testez l'extraction, en essayant de faire réciter au modèle des passages connus, et ajoutez des filtres en sortie. Avec un service externe, vérifiez ce que le fournisseur fait de vos données.

## Scène 6 · Questions à poser au cadrage

Au cadrage, posez trois questions. Nos données d'entraînement contiennent-elles des secrets ou des données personnelles ? Qui teste l'extraction avant la mise en production ? Et notre fournisseur réutilise-t-il nos données pour entraîner ses modèles ?

## Scène 7 · À retenir

À retenir : un modèle peut restituer mot pour mot ce qu'il a vu souvent. Nettoyez vos données avant l'entraînement, testez l'extraction, et filtrez les sorties. Prochaine capsule : documenter un système d'IA.
