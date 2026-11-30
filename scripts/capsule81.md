# Capsule 81 · Désapprentissage

Texte de la voix off (295 mots).

## Scène 1 · Accroche

Effacer une ligne dans une base de données prend une seconde. Faire oublier la même information à un modèle entraîné, c'est une tout autre affaire.

## Scène 2 · Le désapprentissage

Le désapprentissage, en anglais machine unlearning, vise à faire oublier une donnée à un modèle. Par exemple une donnée personnelle, un contenu protégé par le droit d'auteur, ou une information dangereuse. Problème : le modèle ne range pas ses données comme des fiches. Elles sont diluées dans ses paramètres, comme du sucre dans un café.

## Scène 3 · Réentraîner ou oublier

Réentraîner le modèle sans la donnée serait le plus propre, mais c'est très coûteux. Il existe des méthodes d'oubli ciblé, plus légères, mais imparfaites et difficiles à vérifier. L'information peut ressortir par une formulation détournée : le modèle refuse de donner une adresse, puis la glisse dans une lettre.

## Scène 4 · Le droit à l'effacement

Cela touche le droit à l'effacement du RGPD, le règlement européen sur les données personnelles. En principe, une personne peut demander que ses données soient supprimées. Comment l'appliquer à un modèle entraîné reste discuté : c'est votre juriste qui tranche.

## Scène 5 · Ce que ça change côté produit

Côté produit, misez sur la prévention. Évitez les données personnelles dans l'entraînement ou le fine-tuning, l'ajustement d'un modèle sur vos données. Préférez le RAG, qui va chercher vos documents au moment de la question. Là, supprimer un document de la base est simple, et facile à contrôler, à condition de purger aussi les copies et les caches.

## Scène 6 · Questions à poser au cadrage

Au cadrage, posez trois questions. Des données personnelles entrent-elles dans l'entraînement ou le fine-tuning ? Peut-on passer par le RAG à la place ? Et comment traitons-nous une demande d'effacement ?

## Scène 7 · À retenir

À retenir : un modèle n'oublie pas sur commande. Gardez les données sensibles hors de l'entraînement, dans des documents que vous pouvez supprimer. Prochaine capsule : lire un classement de modèles, sans se laisser piéger par les scores.
