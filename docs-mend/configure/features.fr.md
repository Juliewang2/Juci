# Activer et désactiver

## Ce que `mend` active

| Fonctionnalité | Réglage | Pourquoi |
|---|---|---|
| docs | `agent.docs.enabled` | la documentation officielle avant de deviner |
| mcp | `agent.mcp.enabled` | la documentation en ligne pour ce qui n'est pas local |
| todo | `agent.todo.enabled` | un plan pour les longues tâches, sans coût |
| tools | `agent.tools.enabled` | navigation dans le code, installée dans votre dossier personnel |
| spill | `agent.spill.enabled` | les sorties énormes enregistrées dans `/tmp/mend-outputs` |
| compact | `agent.compact.enabled` | les longues sessions restent dans le contexte du modèle |
| hooks | `agent.hooks.enabled` | la vérification de syntaxe Python |

Désactivées : `hints`, `rag` et `subagent`. Les deux premières indexent un dépôt Python au démarrage ; les
sous-agents ajoutent des appels au modèle. La ligne `features: …` sous l'ouverture montre ce qui est activé.

## Changer pour une seule fois

```bash
mend -c rag_cmd                        # ajouter une fonctionnalité par son nom
mend -c agent.mcp.enabled=false        # en retirer une
mend -c mes-reglages.yaml              # un fichier de réglages
mend --bare                            # tout désactivé : l'agent d'origine avec l'écran de Juci
```

Les noms sont ceux des fichiers de `miniplus/config/` : `compact`, `docs`, `hints`, `hooks`, `mcp`, `rag_cmd`,
`rag_inject`, `review`, `spill`, `subagent`, `todo`, `tools`.

## Changer pour toujours

Mettez vos réglages dans un fichier et utilisez-le à chaque fois, par exemple dans le raccourci PowerShell :

```yaml
# ~/mend.yaml
agent:
  mcp:
    enabled: false
  output_lines: 20
  whitelist_actions: ["^ls", "^cat ", "^git diff"]
```

```powershell
function mend { wsl.exe --cd "$((Get-Location).ProviderPath)" -e /home/<vous>/.local/share/juci/venv/bin/mend -c /home/<vous>/mend.yaml @args }
```

## Ordre

Les réglages sont fusionnés dans cet ordre ; le dernier l'emporte :

1. `src/minisweagent/config/mini.yaml` : invites et limites de l'agent de base
2. `miniplus/config/base.yaml` : toutes les fonctionnalités, désactivées
3. le profil local de Juci (sauté avec `--bare`)
4. chaque `-c`, dans l'ordre donné
5. les options comme `-y`, `-l`, `-m`
