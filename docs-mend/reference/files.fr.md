# Fichiers et dossiers

| Chemin | Contient |
|---|---|
| `~/.config/mend/.env` | modèle par défaut, clés d'API (lisible par vous seul) |
| `~/.config/mend/docs/<bibliothèque>/` | la bibliothèque de documentation |
| `~/.config/mend/interactive_history.txt` | ce que vous avez tapé aux invites (sans les clés) |
| `~/.config/mend/last_mend_run.traj.json` | la trace de la dernière exécution (`-o` pour changer) |
| `~/.local/share/mend/` | le script de navigation dans le code, et ses commandes dans `bin/` |
| `/tmp/mend-outputs/` | les longues sorties de commandes |

Sous Windows, tout cela se trouve dans WSL. Ouvrez `\\wsl.localhost\Ubuntu\home\<vous>\.config\mend` dans
l'Explorateur pour les voir.

## La trace d'exécution

Le fichier de trajectoire contient chaque message envoyé au modèle et reçu de lui, puis `info` avec :

| Clé | Contenu |
|---|---|
| `exit_status`, `submission` | comment l'exécution s'est terminée |
| `model_stats` | coût et nombre d'appels au modèle |
| `config` | les réglages utilisés |
| `hooks`, `compactions`, `todos`, `hints`, `rag`, `subagents`, `mcp` | ce que chaque fonctionnalité a fait, quand elle était activée |

## Dans le dépôt

| Chemin | Contient |
|---|---|
| `miniplus/run/mend.py` | la commande `mend` et son profil local |
| `miniplus/agents/mend_agent.py`, `miniplus/ui/mend.py` | l'interface du terminal et ses textes |
| `miniplus/agents/plus_agent.py` | là où chaque fonctionnalité se branche sur l'agent |
| `miniplus/config/*.yaml` | un interrupteur par fonctionnalité |
| `miniplus/knowledge/` | bibliothèque de documentation, client MCP, téléchargeur de documentation |
| `src/minisweagent/` | l'agent de base, inchangé depuis mini-swe-agent |
