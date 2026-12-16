# Recherche dans le dépôt et sous-agents

Ces fonctionnalités ont été conçues pour les grands dépôts Python et les évaluations. Elles sont désactivées dans
Juci ; activez-les quand elles conviennent à votre projet.

## Recherche dans le dépôt (RAG)

`mend -c rag_cmd` indexe le code Python du dépôt (hors tests) au démarrage et donne à l'agent :

| Commande | Répond |
|---|---|
| `rag_search <mots ou description>` | les fonctions et classes les plus pertinentes, classées |
| `rag_symbol <nom>` | les fonctions, méthodes et classes dont le nom correspond |
| `repo_map [préfixe de chemin]` | les classes et fonctions de chaque fichier |

`mend -c rag_inject` ajoute plutôt à la tâche, avant que l'agent commence, les cinq fichiers les plus pertinents
avec leurs fonctions clés. La recherche combine BM25, noms de symboles et indices tirés du texte de la tâche. Seuls
les fichiers `.py` sont indexés.

## Indices tirés de la tâche

`mend -c hints` repère dans votre texte les chemins de fichiers, les lignes de pile, les messages d'erreur et les
identifiants, trouve où ces identifiants sont définis, et ajoute le tout à la tâche sous forme de `<hints>`.

## Sous-agents

`mend -c subagent` permet à l'agent de confier une question à un assistant au contexte neuf :

```text
subagent explore "Where is the username length limit set?"
subagent review
```

`explore` enquête en lecture seule et fait son rapport ; `review` relit le `git diff` actuel au regard de la tâche.
Un assistant dispose de 30 étapes et de 0,50 $ au plus, qui comptent dans le coût de l'exécution principale. Ses
écritures sont bloquées, et s'il modifie tout de même des fichiers, le rapport le signale.

!!! note "Relecture automatique"
    `-c review` fait relire chaque patch soumis. Dans Juci, l'agent soumet sans patch, donc cela n'a pas d'effet ;
    demandez plutôt à l'agent de lancer `subagent review`.
