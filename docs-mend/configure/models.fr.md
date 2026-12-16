# Modèles et clés

Juci atteint les modèles via [LiteLLM](https://docs.litellm.ai/docs/providers) : la plupart des fournisseurs
fonctionnent. Les noms de modèle portent le fournisseur : `anthropic/claude-haiku-4-5-20251001`, `openai/gpt-5.4`,
`gemini/<modèle>`.

## Choisir un modèle

| Comment | Durée |
|---|---|
| `/model <nom>` à l'invite d'ouverture | enregistré par défaut |
| `mend -m <nom>` | cette exécution |
| `MSWEA_MODEL_NAME` dans `~/.config/mend/.env` | par défaut |

## Clés

Tapez `/key` à l'invite d'ouverture. Juci demande la variable correspondant au fournisseur du modèle actuel, masque
la saisie, retire espaces et sauts de ligne copiés par erreur, l'enregistre dans `~/.config/mend/.env` et la teste
par une requête d'un seul jeton :

| Vous voyez | Signification |
|---|---|
| `Saved. … accepts this key ✓` | prêt |
| `Saved, but … rejected this key` | mauvaise clé : relancez `/key` |
| `Saved. Could not test it: …` | sans rapport avec la clé : nom de modèle, solde ou réseau |

Les clés saisies avec `/key` ne sont pas ajoutées à l'historique.

## Coût

La ligne de chaque étape montre le coût jusqu'ici ; `/cost` y ajoute la taille du contexte. Une exécution s'arrête
à **3 $** par défaut (*This crack runs deep*). Changez-le avec `mend -l 5`, ou `mend -l 0` pour aucune limite.
Il n'y a pas de limite d'étapes.

Les prix viennent de la liste de LiteLLM. Pour un modèle qu'elle ne connaît pas, ajoutez
`-c model.cost_tracking=ignore_errors`.
