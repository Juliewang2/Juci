# Première réparation

## Enregistrer une clé

Lancez Juci n'importe où et tapez `/key` à l'invite. La clé est masquée pendant la saisie, enregistrée dans
`~/.config/mend/.env`, puis testée aussitôt par une requête d'un seul jeton.

```text
› /key
ANTHROPIC_API_KEY (input hidden): ****************
Saved. anthropic/claude-haiku-4-5-20251001 accepts this key ✓
```

`/key` choisit la variable selon le fournisseur du modèle : `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`,
`GEMINI_API_KEY`, ou `<FOURNISSEUR>_API_KEY`. Pour changer de modèle, tapez `/model <nom>`, par exemple
`/model anthropic/claude-sonnet-4-5`. Au tout premier lancement, Juci peut d'abord demander un modèle et une clé
dans un court dialogue.

## Préparer quelque chose à réparer

Gardez votre projet sous git : toute modification s'annule avec `git checkout .`.

```powershell
mkdir E:\mend-demo; cd E:\mend-demo; git init
Set-Content calc.py "def average(xs):`n    return sum(xs) / len(xs)`n`nprint(average([]))"
mend
```

## Décrire la fêlure

Après l'invite `›`, écrivez comme dans un ticket : ce qui échoue, comment le déclencher, ce que vous attendez.

```text
› python3 calc.py crashes with ZeroDivisionError. An empty list should average to 0.
```

Un long rapport avec une pile d'appels peut aller dans un fichier ; dites alors simplement
`read issue.txt and fix what it describes`.

## Le regarder travailler

Chaque étape affiche le raisonnement du modèle, puis la commande qu'il veut lancer, précédée d'une étiquette comme
` read `, ` edit ` ou ` test `. Par défaut, Juci demande avant d'exécuter quoi que ce soit :

```text
 run  python3 calc.py
Run it?  Enter to go · type to redirect · /h help
›
```

++enter++ l'exécute ; une phrase la refuse et dit à l'agent quoi faire à la place. `/y` arrête les questions (les
commandes risquées demandent toujours). À la fin, la bouteille revient, pleine d'eau :

```text
  ╭─╮
 ╭╯ ╰╮
 │≈≈≈│    Mended. No leaks.
 │███│    6 steps · $0.03
 ╰───╯
```

Vérifiez la modification avec `git diff`. Chaque exécution est aussi enregistrée dans
`~/.config/mend/last_mend_run.traj.json`.

!!! tip "Ensuite"
    [Le terminal](../use/terminal.md) explique tout ce qui s'affiche. [Raccourcis](../use/shortcuts.md) liste
    chaque touche.
