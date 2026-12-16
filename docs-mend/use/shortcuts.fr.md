# Raccourcis et commandes

Appuyez sur ++f1++ à n'importe quelle invite `›` (ou tapez `/h` ou `?`) pour afficher cette liste dans Juci.
++f1++ conserve ce que vous avez déjà tapé.

## À tout moment, à l'invite ›

| Touches | Effet |
|---|---|
| ++f1++ &nbsp; `/h` &nbsp; `?` | afficher la liste des raccourcis |
| ++enter++ | envoyer ce que vous avez tapé |
| ++arrow-up++ / ++arrow-down++ | parcourir les saisies précédentes |
| ++ctrl+r++ | chercher dans les saisies précédentes |

## Avant que la tâche commence

| Touches | Effet |
|---|---|
| `/model` | afficher le modèle actuel |
| `/model <nom>` | changer de modèle et l'enregistrer par défaut, par ex. `/model anthropic/claude-sonnet-4-5` |
| `/key` | enregistrer la clé d'API du fournisseur du modèle ; masquée, enregistrée, testée aussitôt |
| `/docs` | afficher les bibliothèques de documentation, et si la documentation locale et en ligne est activée |
| `/q` &nbsp; ++ctrl+c++ &nbsp; ++ctrl+d++ | quitter |

Tout le reste de ce que vous tapez est la tâche.

## Pendant que l'agent travaille

| Touches | Effet |
|---|---|
| ++ctrl+c++ | pause ; ensuite ++enter++ continue, un texte le réoriente, `/q` arrête |
| ++enter++ | à la question *Run it?* : exécuter la commande |
| un texte | à la question : ne pas exécuter, et dire à l'agent quoi faire à la place |
| `/y` | ne plus demander avant chaque commande (les risquées demandent toujours) |
| `/c` | demander de nouveau avant chaque commande |
| `/cost` | étapes, coût et taille du contexte jusqu'ici |
| `/todo` | afficher la liste de tâches de l'agent |
| `/q` | s'arrêter là |

## Quand l'agent a terminé

| Touches | Effet |
|---|---|
| un texte | lui donner une nouvelle tâche dans la même session ; il garde ce qu'il a appris |
| ++enter++ | terminer |

## Ligne de commande

Les mêmes choix se font au lancement. Voir [La commande mend](../reference/cli.md).

| Lancer avec | Effet |
|---|---|
| `mend -t "..."` | passer l'invite et commencer cette tâche |
| `mend -y` | démarrer sans confirmation des commandes |
| `mend -m <modèle>` | utiliser un autre modèle pour cette fois |
| `mend --bare` | toutes les fonctionnalités supplémentaires désactivées |
| `mend --sandbox` | les commandes s'exécutent dans un conteneur Docker |
