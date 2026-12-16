# Longues sorties, longues sessions

La sortie de chaque commande retourne au modèle, et la conversation grandit à chaque étape. Deux fonctionnalités la
gardent sous contrôle.

## Les longues sorties vont dans un fichier

Au-delà de 10 000 caractères, le modèle reçoit les 3 000 premiers et les 3 000 derniers, avec une note indiquant où
se trouve le texte complet, par exemple `/tmp/mend-outputs/step_7_0.txt`. Il peut ensuite y faire `grep` ou `view`.
Jusqu'à un million de caractères sont conservés. Le terminal affiche *full output saved to …*.

## Les longues sessions sont compressées

Quand une requête atteint 40 000 jetons, la partie ancienne de la conversation est résumée par le modèle en un court
`<context_summary>` : ce qui a été essayé, ce qui a été trouvé, quels fichiers ont changé. Les 10 dernières étapes
sont toujours gardées mot pour mot. La compression suivante attend au moins 10 étapes de plus.

- Seul ce qui est envoyé au modèle est raccourci. Le fichier de trajectoire garde tout.
- Le résumé coûte un appel au modèle de plus ; il s'ajoute au coût affiché à chaque étape.
- Chaque compression est consignée sous `info.compactions`.

!!! note "Réglages"
    `agent.spill.threshold`, `head`, `tail`, `dir` ; `agent.compact.trigger_tokens`, `keep_recent_steps` :
    voir la [Référence des réglages](../configure/reference.md).
