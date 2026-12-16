# Dépannage

## `mend` n'est pas reconnu

PowerShell ne lit son profil qu'à l'ouverture d'une fenêtre : ouvrez-en une nouvelle. Si cela échoue encore,
utilisez le raccourci `.cmd` de l'[Installation](../start/install.md), qui ne dépend d'aucun profil.

## Le modèle a refusé la clé d'API

```text
The model rejected the API key for anthropic/claude-haiku-4-5-20251001.
Run mend again and type /key to set a new one.
```

- Utilisez une clé d'API de la console du fournisseur (pour Anthropic : console.anthropic.com, *API Keys*). Un jeton
  de connexion d'un abonnement de discussion ne fonctionne pas, et le compte doit être approvisionné.
- Tapez `/key` et collez-la. Les sauts de ligne copiés par erreur sont retirés.

## `Saved. Could not test it`

La clé est enregistrée mais le test a échoué pour une autre raison, indiquée après les deux-points : en général le
nom du modèle, un solde vide ou le réseau.

## Juci travaille dans le mauvais dossier

La ligne `working in …` indique le dossier. Quittez avec `/q`, faites `cd` vers votre projet, relancez Juci. Taper
`cd …` comme tâche ne le déplace pas ; Juci vous le rappelle.

## La saisie s'affiche en `****`

Cela arrivait après `/key` dans les premières versions. Quittez avec `/q` et relancez Juci.

## Documentation en ligne : `MCP error`

Le service était injoignable, lent (limite de 60 s) ou saturé. L'agent voit l'erreur et continue. Une clé Context7
gratuite relève les limites : voir [Documentation en ligne](../capabilities/online-docs.md).

## ++f1++ ne fait rien

Certains terminaux gardent ++f1++ pour eux. Tapez `?` ou `/h` à la place.

## Des caractères étranges à la place de la bouteille

Le terminal n'utilise pas UTF-8. Lancez `mend --ascii`, ou passez le terminal en UTF-8.

## `This crack runs deep. Can you take a look?`

L'exécution a atteint son plafond de coût (3 $ sauf réglage). Relancez avec `-l` et un plafond plus haut, ou avec
une tâche plus petite.
