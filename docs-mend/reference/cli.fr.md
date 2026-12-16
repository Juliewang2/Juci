# La commande `mend`

```text
mend [OPTIONS]
```

| Option | Défaut | Signification |
|---|---|---|
| `-t`, `--task TEXTE` | demander | commencer cette tâche sans l'invite d'ouverture |
| `-m`, `--model NOM` | défaut enregistré | modèle pour cette exécution |
| `-y`, `--yolo` | non | exécuter sans demander ; les commandes risquées demandent toujours |
| `-l`, `--cost-limit DOLLARS` | `3` | s'arrêter à ce coût ; `0` pour aucune limite |
| `-c`, `--config SPEC` | aucun | ajouter des réglages : un nom de fonctionnalité, un fichier YAML ou `clé=valeur` ; répétable |
| `--bare` | non | démarrer avec toutes les fonctionnalités supplémentaires désactivées |
| `--sandbox` | non | exécuter les commandes de l'agent dans un conteneur Docker qui ne voit que ce dossier |
| `--image NOM` | `python:3.11` | l'image du conteneur pour `--sandbox` |
| `-o`, `--output CHEMIN` | `~/.config/mend/last_mend_run.traj.json` | où écrire la trace d'exécution |
| `--ascii` / `--unicode` | auto | forcer l'ASCII simple, ou forcer les dessins Unicode |
| `--exit-immediately` | non | ne pas proposer de nouvelle tâche à la fin |
| `--help` | | afficher les options |

## Exemples

```bash
mend                                            # l'usage courant
mend -t "pytest tests/test_dates.py fails, fix it" -y
mend -m openai/gpt-5.4 -l 1
mend -c rag_cmd -c agent.mcp.enabled=false
mend --bare --ascii
mend --sandbox -y                               # le laisser travailler seul, sans risque
mend --sandbox --image swipl:latest             # un projet Prolog
```

## Variables d'environnement

| Variable | Effet |
|---|---|
| `MSWEA_GLOBAL_CONFIG_DIR` | dossier des réglages ; Juci utilise `~/.config/mend` si elle n'est pas définie |
| `MSWEA_MODEL_NAME` | modèle par défaut (aussi dans le `.env` du dossier de réglages) |
| `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, … | clés des fournisseurs |
| `CONTEXT7_API_KEY` | clé facultative pour la documentation en ligne |
| `MSWEA_COST_TRACKING=ignore_errors` | autoriser les modèles sans prix connu |
