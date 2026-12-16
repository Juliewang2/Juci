# Navigation dans le code

Quatre commandes pour lire du code, installées pour le shell au démarrage de Juci (dans `~/.local/share/mend/bin`,
que Juci ajoute au `PATH` du shell). Elles demandent `python3`.

| Commande | Ce qu'elle montre |
|---|---|
| `view <fichier> [début [fin]]` | des lignes numérotées, 300 au plus à la fois ; tout fichier texte |
| `py_outline <fichier>` | les classes et fonctions d'un fichier Python, avec signatures et numéros de ligne |
| `find_def <nom ou Classe.méthode> [chemin]` | où une classe, fonction, méthode ou variable de module est définie |
| `find_refs <nom> [chemin]` | les lignes où un identifiant est utilisé dans le code ; commentaires et chaînes ignorés |

```text
$ find_def add
calc.py:1: def add(a, b)
```

`py_outline`, `find_def` et `find_refs` analysent le Python avec le module standard `ast` : ils comprennent le code,
pas seulement le texte. `find_refs` ignore un nom qui n'apparaît que dans un commentaire, ce que `grep` ne fait pas.
Pour les autres langages, l'agent utilise `grep` et `view`.

Les résultats sont plafonnés (100 références) pour garder la conversation légère.
