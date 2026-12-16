# Demander avant d'agir

Juci exécute des commandes dans votre vrai dossier, sur vos vrais fichiers. Alors, par défaut, il demande d'abord.

## Mode confirmation (par défaut)

Avant l'exécution des commandes de chaque étape :

```text
 edit  sed -i 's/a - b/a + b/' calc.py
Run it?  Enter to go · type to redirect · /h help
›
```

- ++enter++ l'exécute.
- Une phrase la refuse. L'agent apprend que la commande n'a pas été exécutée et lit votre phrase, par exemple
  *utilise plutôt la fonction déjà présente dans utils.py*.

## Mode libre

Tapez `/y` à n'importe quelle invite, ou lancez `mend -y`. Les commandes s'exécutent alors sans question. `/c`
pour revenir en arrière.

Pour laisser toujours passer certaines commandes, ajoutez des expressions régulières à `agent.whitelist_actions`,
par exemple `-c 'agent.whitelist_actions=["^ls", "^cat "]'`.

## Les commandes risquées demandent toujours

Même avec `/y`, celles-ci s'arrêtent et demandent *This change is risky. Go ahead?* :

| Motif | Pourquoi |
|---|---|
| `git commit` | les commits vous appartiennent |
| `git checkout .`, `git restore .` | jette toutes les modifications |
| `git reset --hard` | jette toutes les modifications |
| `rm -r` de `.`, `*`, `/` ou de la racine du projet | supprime le projet |

## Bac à sable

`mend --sandbox` exécute chaque commande dans un conteneur Docker plutôt que sur votre machine :

- Le conteneur ne voit que le dossier d'où vous l'avez lancé, monté en `/work`. Votre dossier personnel, vos
  clés et vos autres projets restent hors d'atteinte.
- Les commandes tournent sous votre utilisateur, pas en root : les fichiers créés par l'agent vous appartiennent.
- Le conteneur est supprimé quand Juci se ferme.

Les modifications dans `/work` restent de vraies modifications de votre projet ; tout le reste (paquets installés,
fichiers supprimés hors du projet) reste dans ce conteneur jetable. C'est la façon sûre d'utiliser `/y`.

L'image par défaut, `python:3.11`, contient Python, git, gcc, g++, make et curl. Choisissez-en une autre avec
`--image`, par exemple `--image swipl:latest` pour Prolog ou `--image node:22` pour JavaScript. Docker doit être
installé ; le premier lancement télécharge l'image.

La bibliothèque de documentation, la documentation en ligne et la liste de tâches fonctionnent de la même façon,
car Juci y répond lui-même.

## Pause

Appuyez sur ++ctrl+c++ pendant que l'agent réfléchit ou exécute une commande. Juci affiche
*Paused here. Pick up anytime.* et attend :

- ++enter++ : continuer.
- Une phrase : continuer avec votre remarque.
- `/q` : arrêter. La trajectoire est enregistrée.

Les commandes interrompues sont marquées `skipped` et signalées au modèle comme non exécutées.

## À la fin

Juci affiche le résultat, puis demande *Anything else to mend?*. Tapez une nouvelle tâche pour continuer dans la
même session, ou ++enter++ pour terminer. Lancez avec `--exit-immediately` pour sauter cette question.

!!! note "Exécutions sans surveillance"
    Si Juci n'a pas de terminal où poser la question (par exemple si son entrée est redirigée), il ne demande
    pas : il exécute toutes les commandes, y compris les risquées.
