# Le terminal

## L'ouverture

```text
  ╭─╮      补   Juci
 ╭╯ ╰╮
 │ ╱ │    Broken? Don't toss it. Mend it.
 │╱  │
 ╰───╯    Good afternoon. What needs mending?
working in /mnt/e/project · anthropic/claude-haiku-4-5-20251001 · F1 for shortcuts
features: docs · mcp · todo · tools · spill · compact · hooks
›
```

- La bouteille fêlée et le sceau vermillon <span class="mend-seal">补</span> (*réparer*).
- Une salutation qui suit l'heure : matin, après-midi, soir, et « Still up? » après 23 h.
- **working in** : le dossier que l'agent va lire et modifier. Si ce n'est pas le bon, quittez, faites `cd`,
  relancez.
- **features** : ce qui est activé. Voir [Activer et désactiver](../configure/features.md).

## Chaque étape

```text
──────────────────────── step 3 · $0.02 ────────────────────────
add() subtracts instead of adding. Fix it.
Found it, right here.
╱ observe  ╱ reproduce  ╱ locate  ╱ understand  ┼ mend  ≈ verify
 edit  sed -i 's/a - b/a + b/' calc.py
✓ exit 0
```

| Marque | Signification |
|---|---|
| `step 3 · $0.02` | appels au modèle jusqu'ici, et dépense |
| texte simple | le raisonnement du modèle |
| ` edit ` et autres étiquettes | le genre de commande qui suit (tableau ci-dessous) |
| ligne `╱ … ┼ … ≈` | la phase de la réparation ; affichée quand elle change |
| `✓ exit 0` / `✗ exit 1` | le code de retour de la commande |
| texte gris | les 12 premières lignes de la sortie ; `… N more lines` au-delà. Le modèle voit toujours tout |
| `skipped` | une commande non exécutée, parce que vous l'avez refusée ou mise en pause |

### Étiquettes

| Étiquette | Pour les commandes qui |
|---|---|
| ` read ` | affichent des fichiers : `cat`, `head`, `sed -n`, `ls`, `git diff`, `view`… |
| ` search ` | cherchent : `grep`, `find`, `rg`, `find_def`, `rag_search`… |
| ` edit ` | modifient des fichiers : `sed -i`, `cat > fichier`, `tee`, `patch`, écritures Python |
| ` test ` | lancent des tests : `pytest`, `tox`, `runtests.py`, `manage.py test`… |
| ` web ` | vont sur le réseau : `curl`, `wget`, URL |
| ` commit ` | `git commit` |
| ` run ` | tout le reste |

### Phases

Les marques dessinent un bol en réparation : des fêlures (`╱`) pendant l'examen, une agrafe (`┼`) pendant les
retouches, de l'eau (`≈`) pendant la vérification. Juci devine la phase d'après les commandes : c'est un repère,
pas une certitude.

| Phase | En général quand l'agent |
|---|---|
| Observe | lance ses premières commandes |
| Reproduce | lance un script de reproduction (`python repro.py`, `python -c ...`) |
| Locate | cherche dans le code |
| Understand | lit des fichiers ou l'historique (`git log`, `git blame`) |
| Mend | modifie des fichiers |
| Verify | lance des tests, ou n'importe quoi après une modification |

### Pendant que le modèle réfléchit

Un symbole doré tourne, `◇ ◈ ◆ ◈`, à côté d'une phrase liée à la phase, comme *Finding the crack…* ou
*Any leaks?*.

### Messages courts

| Message | Quand |
|---|---|
| Got it to crack! | une reproduction a échoué comme le décrit le bug |
| Found it, right here. | la première modification |
| No leaks ✓ | les tests passent après une modification |
| Not quite. Trying again. | les tests échouent après une modification |
| A tool slipped. Retrying. | une commande a expiré, ou la réponse du modèle était mal formée |
| I can't make it crack. How do you trigger it? | le modèle dit ne pas pouvoir reproduire le bug |

## La fin

```text
  ╭─╮
 ╭╯ ╰╮
 │≈≈≈│    Done. Good as new.
 │███│    6 steps · $0.03
 ╰───╯
```

| Bouteille | Message | Quand |
|---|---|---|
| pleine d'eau | Mended. No leaks. / Done. Good as new. / Stronger than before. | soumis après modification |
| encore fêlée | That's not a crack. It's part of the design. | soumis sans rien changer |
| agrafée | Paused here. Pick up anytime. | vous l'avez arrêté avec `/q` |
| agrafée ou fêlée | This crack runs deep. Can you take a look? | limite d'étapes ou de coût atteinte |

## Terminaux simples

Si le terminal ne peut pas afficher ces caractères, Juci passe à des dessins ASCII et à un symbole `- \ | /`.
On peut le forcer avec `mend --ascii`.
