# Capsule 78 · Fusion de modèles

Texte de la voix off (288 mots).

## Scène 1 · Accroche

On peut obtenir un nouveau modèle sans l'entraîner, en mélangeant les poids de plusieurs modèles existants. Cela s'appelle la fusion de modèles, en anglais model merging. L'idée surprend, mais elle fonctionne parfois très bien.

## Scène 2 · Le principe

Les poids, ce sont les très nombreux réglages internes d'un modèle. Partez d'un modèle de base, ajusté une fois pour le juridique, une autre fois pour le code. La fusion combine leurs poids, par exemple en faisant une moyenne. Le modèle obtenu garde une partie des deux compétences, sans réentraînement complet.

## Scène 3 · La même pâte de base

Pensez à des recettes issues de la même pâte de base : une version sucrée, une version aux herbes. On peut les marier, car elles partagent la même pâte. Avec deux pâtes différentes, ça ne marche pas. De même, la fusion fonctionne en général entre modèles de même architecture et de même origine.

## Scène 4 · Ensemble, routage et fusion

Ne confondez pas trois idées voisines. Un ensemble de modèles fait travailler plusieurs modèles, puis les fait voter. Le routage envoie chaque question au modèle le plus adapté. La fusion, elle, produit un seul modèle.

## Scène 5 · Ce que ça change côté produit

Côté produit, évaluez systématiquement : le résultat est imprévisible, avec des gains possibles, mais aussi des pertes. Testez chaque compétence d'origine, pas seulement la nouvelle. Et vérifiez les licences : chaque modèle fusionné apporte les siennes. Sur ce point, le juridique tranche.

## Scène 6 · Questions à poser au cadrage

Au cadrage, posez trois questions. Nos modèles partagent-ils la même base ? Quelles compétences d'origine devons-nous retester ? Et les licences des modèles fusionnés sont-elles compatibles avec notre usage ?

## Scène 7 · À retenir

À retenir : la fusion combine les poids de modèles issus d'une même base, sans réentraînement complet. Le résultat est imprévisible : évaluez tout, et vérifiez les licences. Prochaine capsule : les récompenses vérifiables, entraîner un modèle sur des réponses qu'on peut contrôler.
