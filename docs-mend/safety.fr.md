# Sécurité et équité

## Vos fichiers

- Juci exécute des commandes **dans votre dossier, sur vos vrais fichiers**. Travaillez dans un dépôt git : `git diff`
  montre chaque modification et `git checkout .` les annule.
- Par défaut, il demande avant chaque commande. Les commandes risquées (commit, abandon des modifications,
  suppression du projet) demandent même après `/y`. Voir [Demander avant d'agir](use/modes.md).
- Sans terminal où poser la question, Juci ne demande rien du tout. Ne le laissez pas travailler sans surveillance
  sur des fichiers auxquels vous tenez.
- `mend --sandbox` exécute les commandes dans un conteneur Docker qui ne voit que le dossier du projet. Utilisez-le
  chaque fois que vous laissez l'agent travailler seul. Voir [Demander avant d'agir](use/modes.md).

## Vos clés

- Les clés sont enregistrées dans `~/.config/mend/.env`, lisible par vous seul.
- `/key` masque la saisie et la garde hors de l'historique.
- Ne collez jamais une clé dans le texte d'une tâche : la tâche est envoyée au fournisseur du modèle.

## Ce qui quitte votre machine

| Destinataire | Quoi |
|---|---|
| le fournisseur du modèle | votre tâche, les commandes de l'agent et leurs sorties, c'est-à-dire la part de votre code qu'il lit |
| Context7 (documentation en ligne) | des noms de bibliothèques et de courtes questions |

Désactivez la documentation en ligne avec `mend -c agent.mcp.enabled=false`. Tout le reste reste local : la
bibliothèque de documentation, les index, la liste de tâches.

## Du texte qui n'est pas une instruction

La documentation, les résultats de recherche, les indices et les réponses en ligne peuvent contenir du texte écrit
par n'importe qui. Juci les présente au modèle comme des données, non comme des instructions.

## Évaluations

Juci a été développé avec des expériences SWE-bench. Ces exécutions n'utilisent pas la commande `mend` et démarrent
avec toutes les fonctionnalités désactivées : la référence est l'agent d'origine. Chaque fonctionnalité est mesurée
en l'activant seule. La documentation en ligne doit rester **désactivée** pendant les évaluations, car une
recherche sur le web peut trouver le correctif publié. L'agent ne reçoit que le texte de l'issue, jamais d'indices
ni le patch de référence.
