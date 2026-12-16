# Comment fonctionne Juci

Juci est volontairement simple. Il est construit sur [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent),
dont le cœur tient en une centaine de lignes de Python.

## Une seule boucle

```mermaid
sequenceDiagram
    participant V as Vous
    participant Juci
    participant M as Modèle
    participant Shell
    V->>Juci: décrire le bug
    loop jusqu'à ce que l'agent soumette
        Juci->>M: toute la conversation jusqu'ici
        M-->>Juci: raisonnement + commandes shell
        Juci->>V: on l'exécute ? (sauf /y)
        Juci->>Shell: exécuter dans votre dossier
        Shell-->>Juci: sortie et code de retour
    end
    Juci->>V: résultat, coût, et la bouteille
```

- Le modèle n'a qu'un outil : un shell bash dans le dossier du projet.
- Chaque commande et sa sortie reviennent dans la conversation ; le modèle voit exactement ce que vous voyez.
- L'agent termine en affichant `COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT`. Juci propose alors une nouvelle tâche.

## Les couches

| Couche | Ce que c'est | Où |
|---|---|---|
| Cœur de l'agent | la boucle ci-dessus, identique à mini-swe-agent | `src/minisweagent/` |
| Extensions | des fonctionnalités activables une à une : documentation, MCP, tâches, navigation, hooks… | `miniplus/` |
| Interface | le sceau, les étiquettes, les marques de progression, les invites et raccourcis | `miniplus/agents/mend_agent.py`, `miniplus/ui/mend.py` |
| Commande | `mend` : choisit les fonctionnalités adaptées à votre machine et lance l'interface | `miniplus/run/mend.py` |

Chaque extension est désactivée tant qu'on ne l'active pas ; toutes désactivées, l'agent se comporte exactement
comme mini-swe-agent. `mend` active un ensemble adapté au travail en local : voir
[Activer et désactiver](../configure/features.md).

## Commandes supplémentaires

Certaines fonctionnalités ajoutent des commandes que le modèle peut appeler. La plupart, comme `docs_search` ou
`todo`, n'atteignent jamais le shell : Juci les reconnaît et y répond lui-même. Les commandes de navigation
(`find_def`, `view`…) sont de petits scripts installés là où le shell les trouve. La liste complète est dans
[Commandes de l'agent](../reference/agent-commands.md).
