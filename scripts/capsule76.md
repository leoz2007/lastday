# Capsule 76 · Planifier un agent

Texte de la voix off (286 mots).

## Scène 1 · Accroche

Un agent ne suit pas un script figé : à chaque étape, il décide de sa prochaine action. Bien décider, c'est toute la différence entre un agent efficace et un agent qui tourne en rond. Voyons comment il s'y prend concrètement.

## Scène 2 · La boucle ReAct

Premier schéma, la boucle dite ReAct, de l'anglais reasoning and acting, raisonner et agir. L'agent raisonne, agit, par exemple en appelant un outil, puis observe le résultat. Et il recommence. Comme un cuisinier qui goûte la sauce avant d'ajouter du sel.

## Scène 3 · Planifier puis exécuter

Deuxième schéma : planifier d'abord, puis exécuter, en anglais plan-and-execute. L'agent écrit la liste des étapes, puis les déroule. Si un imprévu survient, par exemple un fichier introuvable, il replanifie. Comme un GPS qui recalcule l'itinéraire après une route barrée.

## Scène 4 · L'auto-critique

Troisième technique, l'auto-critique. Avant de rendre, l'agent relit son travail et le compare à la demande. Comme relire un mail avant de l'envoyer. Il repère parfois une erreur, mais pas toujours : ce n'est donc pas une garantie.

## Scène 5 · Ce que ça change côté produit

Côté produit, planifier a un prix : plus de tokens, donc plus de coût et de délai. Mais un bon plan évite souvent de tourner en rond. Et un plan visible permet à l'humain de le valider avant l'exécution, comme un devis avant les travaux.

## Scène 6 · Questions à poser au cadrage

Au cadrage, posez trois questions. Nos tâches sont-elles assez longues pour justifier un plan ? Qui valide le plan avant les actions sensibles, comme un envoi ou une suppression ? Et que fait l'agent quand un imprévu survient ?

## Scène 7 · À retenir

À retenir : un agent alterne raisonner, agir et observer, ou bien planifie, exécute, et replanifie au besoin. Rendez le plan visible, pour qu'un humain le valide avant d'agir. Prochaine capsule : long contexte ou RAG, faut-il tout envoyer au modèle ?
