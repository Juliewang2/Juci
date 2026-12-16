# Vérifications (hooks)

Les hooks sont de petites fonctions qui s'exécutent à des moments précis et peuvent ajouter une note pour le
modèle ou arrêter une action.

## Activée dans Juci : la vérification de syntaxe

Après chaque commande, Juci regarde les fichiers Python modifiés selon `git diff` et les analyse. Si l'un d'eux ne
s'analyse plus, le modèle le voit aussitôt :

```text
<syntax_check>
Syntax errors in modified files:
calc.py:1: expected ':'
</syntax_check>
```

Cela ne fonctionne que dans un dépôt git.

## Événements

| Événement | Quand | Un hook peut |
|---|---|---|
| `session_start` / `session_end` | autour de toute l'exécution | consigner |
| `pre_query` / `post_query` | autour de chaque appel au modèle | consigner |
| `pre_command` | avant une commande | la bloquer, ou la réécrire |
| `post_command` | après une commande | ajouter une note à sa sortie |
| `pre_submit` | quand l'agent soumet | refuser la soumission une fois, avec ses raisons |

## Hooks intégrés

| Hook | Événement | Rôle |
|---|---|---|
| `miniplus.hooks.builtin.syntax_check` | post_command | la vérification ci-dessus |
| `miniplus.hooks.builtin.block_dangerous` | pre_command | bloque `git commit`, `git checkout .`, `git reset --hard`, `rm -r` du projet |
| `miniplus.hooks.builtin.check_submission` | pre_submit | refuse les patchs vides, ceux qui touchent aux tests, ceux qui ont des erreurs de syntaxe |
| `miniplus.subagents.review_submission` | pre_submit | un relecteur lit d'abord le patch |
| `miniplus.hooks.builtin.shell` | tous | lance une commande shell de votre choix ; un échec bloque (événements pre_) ou devient une note |

`block_dangerous`, `check_submission` et `review_submission` sont écrits pour les évaluations, où le résultat est
un patch. Dans Juci, les commandes risquées vous sont de toute façon soumises ([Demander avant d'agir](../use/modes.md)).

## Vos propres hooks

```yaml
agent:
  hooks:
    enabled: true
    handlers:
      - {event: post_command, function: miniplus.hooks.builtin.syntax_check}
      - {event: post_command, function: miniplus.hooks.builtin.shell, kwargs: {command: "ruff check --quiet ."}}
```

Un hook est n'importe quelle fonction importable `f(agent, *, event, **payload) -> dict | None`. Renvoyez
`{"block": "raison"}`, `{"command": "nouvelle commande"}` (pre_command) ou `{"context": "note"}` (post_command),
ou `None` pour ne rien faire. Chaque résultat est consigné sous `info.hooks`.
