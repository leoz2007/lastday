# Capsule 91 · Confidentialité différentielle

Texte de la voix off (296 mots).

## Scène 1 · Accroche

Retirer les noms ne suffit pas toujours à l'anonymiser. Un code postal, une date de naissance et un genre, croisés avec une autre source, peuvent suffire à retrouver quelqu'un.

## Scène 2 · La réidentification

C'est la réidentification. Imaginez un fichier médical sans noms, et une liste électorale publique. En croisant les deux sur quelques attributs, on relie une ligne à une personne. Le fichier semblait anonyme : il ne l'était pas.

## Scène 3 · Le principe du bruit calibré

La confidentialité différentielle, en anglais differential privacy, part d'une autre idée. On ajoute un bruit calibré aux résultats, par exemple à une statistique. Assez de bruit pour qu'on ne puisse pas savoir si une personne précise était dans les données. Assez peu pour garder la tendance. Comme une photo de foule floutée : on voit la foule, pas les visages.

## Scène 4 · Le budget de confidentialité

Le réglage s'appelle le budget de confidentialité. C'est un curseur. Plus il est serré, plus le bruit est fort : la protection monte, la précision baisse. On l'utilise pour des statistiques publiées, et parfois pour l'entraînement des modèles. Le coût : des résultats moins précis.

## Scène 5 · Ce que ça change côté produit

Côté produit, distinguez deux mots. La pseudonymisation remplace le nom par un code : c'est réversible, et ce sont toujours des données personnelles au sens du RGPD, le règlement européen sur les données. L'anonymisation, elle, doit empêcher toute réidentification par des moyens raisonnables. Le juridique et le DPO, délégué à la protection des données, tranchent.

## Scène 6 · Questions à poser au cadrage

Au cadrage, posez trois questions. Nos données sont-elles pseudonymisées, ou vraiment anonymisées ? Quels croisements permettraient de réidentifier quelqu'un ? Et quelle précision sommes-nous prêts à perdre ?

## Scène 7 · À retenir

À retenir : retirer les noms ne suffit pas toujours. Le bruit calibré protège, au prix d'un peu de précision. Faites valider vos choix par le juridique et le DPO. Prochaine capsule : la mémorisation, quand un modèle retient ses données d'entraînement.
