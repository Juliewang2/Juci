# Commandes de l'agent

Le modèle travaille dans un shell bash : toute commande shell est possible. Les fonctionnalités ci-dessous ajoutent
leurs propres commandes. Celles marquées *Juci* reçoivent leur réponse de Juci lui-même et n'atteignent jamais le
shell ; les autres sont des scripts dans le `PATH` du shell. Chacune se lance seule, pas dans un tube.

| Commande | Fonctionnalité | Nature | Rôle |
|---|---|---|---|
| `docs_search [--lib L] <question>` | docs | Juci | chercher dans la bibliothèque de documentation |
| `docs_read <L> <fichier> [ligne]` | docs | Juci | lire 150 lignes d'un fichier de documentation |
| `search_online <bibliothèque> <question>` | mcp | Juci | chercher la documentation en ligne |
| `mcp_tools [serveur]` | mcp | Juci | lister les serveurs MCP ou les outils d'un serveur |
| `mcp_call <serveur> <outil> '<json>'` | mcp | Juci | appeler un outil MCP |
| `todo add <texte>` / `done <n>` / `list` | todo | Juci | tenir une liste de tâches |
| `view <fichier> [début [fin]]` | tools | script | lignes numérotées, 300 au plus |
| `py_outline <fichier>` | tools | script | classes et fonctions d'un fichier Python |
| `find_def <nom> [chemin]` | tools | script | où un nom Python est défini |
| `find_refs <nom> [chemin]` | tools | script | où un nom Python est utilisé |
| `rag_search <description>` | rag_cmd | Juci | fonctions et classes Python pertinentes |
| `rag_symbol <nom>` | rag_cmd | Juci | définitions par nom |
| `repo_map [préfixe]` | rag_cmd | Juci | plan des fichiers |
| `subagent explore "<question>"` | subagent | Juci | un assistant en lecture seule enquête |
| `subagent review` | subagent | Juci | un assistant relit `git diff` |
| `echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT` | toujours | shell | l'agent a terminé |

Ce que renvoient ces commandes (documentation, résultats de recherche, pages web) est présenté au modèle comme des
données, non comme des instructions.
