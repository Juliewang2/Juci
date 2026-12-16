# Fonctionnalités

Chaque fonctionnalité est un interrupteur. `mend` active celles marquées **oui** ; les autres sont à un `-c` près
(voir [Activer et désactiver](../configure/features.md)).

| Si vous devez… | Utiliser | Dans Juci | Lire |
|---|---|---|---|
| vérifier une syntaxe, une API ou une fonction intégrée avant de deviner | `docs_search`, `docs_read` | oui | [Bibliothèque de documentation](knowledge-base.md) |
| consulter une bibliothèque sans documentation locale | `search_online`, `mcp_call` | oui | [Documentation en ligne](online-docs.md) |
| trouver définitions et usages dans du code Python | `find_def`, `find_refs`, `py_outline`, `view` | oui | [Navigation dans le code](navigation.md) |
| garder un plan sur une longue tâche | `todo` | oui | [Liste de tâches](todo.md) |
| tenir face aux sorties énormes et aux longues sessions | sorties sur disque, compression | oui | [Longues sorties, longues sessions](context.md) |
| repérer un fichier Python cassé dès qu'il casse | hook de vérification de syntaxe | oui | [Vérifications](checks.md) |
| chercher par le sens dans un grand dépôt Python | `rag_search`, `rag_symbol`, `repo_map` | non | [Recherche et sous-agents](repository-features.md) |
| confier une grande question à un assistant | `subagent explore`, `subagent review` | non | [Recherche et sous-agents](repository-features.md) |

Les commandes de la deuxième colonne sont utilisées **par l'agent**, pas tapées par vous. Le modèle décide quand
s'en servir ; les instructions qu'il reçoit décrivent chacune.
