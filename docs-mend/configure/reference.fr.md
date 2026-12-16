# Référence des réglages

Tous les réglages sont sous `agent.` (ou `model.`). Les valeurs par défaut sont celles du code ; **Juci** indique
une valeur différente fixée par le profil local de `mend`.

## Agent et écran

| Réglage | Défaut | Signification |
|---|---|---|
| `mode` | `confirm` | `confirm` demande avant les commandes, `yolo` non (`-y`, `/y`) |
| `whitelist_actions` | `[]` | expressions régulières des commandes jamais soumises à confirmation |
| `confirm_exit` | `true` | proposer une nouvelle tâche à la fin (`--exit-immediately` le désactive) |
| `output_lines` | `12` | lignes de sortie affichées par commande ; le modèle voit tout |
| `ascii` | auto | dessins et symbole tournant en ASCII simple (`--ascii`) |
| `cost_limit` | `3` | en dollars ; `0` pour aucune (`-l`) |
| `step_limit` | `0` | appels au modèle ; `0` pour aucune |

## docs

| Réglage | Défaut | Signification |
|---|---|---|
| `docs.enabled` | `false` (**Juci** : `true`) | la bibliothèque de documentation |
| `docs.dir` | `~/.config/mend/docs` | un sous-dossier par bibliothèque |
| `docs.chunk_chars` | `1500` | les sections plus longues sont coupées aux lignes vides |
| `docs.max_results` | `5` | sections par recherche |
| `docs.result_chars` | `900` | caractères affichés par section |

## mcp

| Réglage | Défaut | Signification |
|---|---|---|
| `mcp.enabled` | `false` (**Juci** : `true`) | `search_online`, `mcp_tools`, `mcp_call` |
| `mcp.servers` | `context7` | nom → `url` et `headers` |
| `mcp.docs_server` | `context7` | le serveur derrière `search_online` |
| `mcp.max_chars` | `6000` | réponse la plus longue transmise au modèle |
| `mcp.timeout` | `60` | secondes par appel, connexion comprise |

## todo, tools

| Réglage | Défaut | Signification |
|---|---|---|
| `todo.enabled` | `false` (**Juci** : `true`) | la commande `todo` |
| `tools.enabled` | `false` (**Juci** : `true`) | `view`, `py_outline`, `find_def`, `find_refs` |
| `tools.bin_dir` | `/usr/local/bin` (**Juci** : `~/.local/share/mend/bin`) | où vont les commandes ; doit être dans le `PATH` |
| `tools.lib_dir` | `/opt/miniplus` (**Juci** : `~/.local/share/mend`) | où va leur script |

## spill, compact

| Réglage | Défaut | Signification |
|---|---|---|
| `spill.enabled` | `false` (**Juci** : `true`) | enregistrer les longues sorties dans des fichiers |
| `spill.threshold` | `10000` | caractères au-delà desquels une sortie est enregistrée |
| `spill.head` / `spill.tail` | `3000` / `3000` | caractères gardés dans la conversation |
| `spill.max_saved_chars` | `1000000` | caractères enregistrés dans le fichier |
| `spill.dir` | `/tmp/outputs` (**Juci** : `/tmp/mend-outputs`) | où vont les fichiers |
| `compact.enabled` | `false` (**Juci** : `true`) | résumer les anciennes étapes |
| `compact.trigger_tokens` | `40000` | taille de requête qui déclenche un résumé |
| `compact.keep_recent_steps` | `10` | étapes toujours gardées en entier |
| `compact.summarizer_kwargs` | `{}` | par ex. `{model_name: ...}` pour résumer avec un modèle moins cher |

## hooks

| Réglage | Défaut | Signification |
|---|---|---|
| `hooks.enabled` | `false` (**Juci** : `true`) | exécuter les hooks |
| `hooks.handlers` | `block_dangerous`, `syntax_check`, `check_submission` (**Juci** : `syntax_check`) | liste de `{event, function, kwargs}` |

## hints, rag, subagent

| Réglage | Défaut | Signification |
|---|---|---|
| `hints.enabled` | `false` | indices tirés du texte de la tâche |
| `hints.max_symbols` / `max_defs` / `max_path_matches` | `10` / `3` / `3` | limites sur les indices |
| `rag.commands` | `false` | `rag_search`, `rag_symbol`, `repo_map` |
| `rag.inject` | `false` | fichiers pertinents ajoutés à la tâche |
| `rag.inject_files` / `chunks_per_file` | `5` / `3` | taille de la liste ajoutée |
| `rag.max_results` | `10` | résultats par `rag_search` |
| `rag.retrieval.sources` | `[bm25, symbol, hints]` | ajoutez `vector` pour les plongements (lent sans GPU) |
| `subagent.enabled` | `false` | `subagent explore` / `review` |
| `subagent.step_limit` / `cost_limit` | `30` / `0.5` | par assistant |
