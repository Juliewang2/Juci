# Liste de tâches

Sur les tâches longues, l'agent peut tenir un plan :

```text
todo add <texte>
todo done <numéro>
todo list
```

La liste vit dans Juci, pas dans vos fichiers. Tant qu'elle contient des éléments, elle s'affiche après la sortie
de chaque commande : le plan reste sous les yeux du modèle, même dans une longue session. Tapez `/todo` à une
invite pour la voir vous-même.

La liste est enregistrée dans la trajectoire sous `info.todos`.
