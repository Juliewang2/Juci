<div align="center">

[English](README.md) · [中文](README.zh.md) · **Français**

<pre>
  ╭─╮
 ╭╯ ╰╮      补   Juci
 │ ╱ │
 │╱  │      Brisé, mais pas jeté. Réparé, mais pas caché.
 ╰───╯
</pre>

</div>

> Un bol se brise. Le réparateur ne cache pas la blessure.
>
> Il suit la fêlure jusqu'au bout,
> pose ses agrafes une à une,
> puis remplit le bol d'eau.
>
> Rien ne suinte.
> Le bol retourne sur la table, la fêlure toujours là,
> devenue une part de son histoire.
>
> **Juci** traite le code de la même façon.

*Juci* (锔瓷, *jū cí*) est l'art ancien de réparer la porcelaine avec des agrafes. Lire
[son histoire](docs-mend/story.fr.md).

## Démarrer

Téléchargez ou clonez ce dépôt, puis :

| Sous | Faire |
|---|---|
| **Windows** | double-cliquez sur **`install.bat`** (il faut [WSL](https://learn.microsoft.com/fr-fr/windows/wsl/install) ; l'installateur vous le dit s'il manque) |
| **Linux, macOS, WSL** | lancez **`./install.sh`** dans un terminal |

L'installateur prépare tout et propose de télécharger la bibliothèque de documentation. Ensuite, dans n'importe quel
dossier de projet :

```bash
mend
```

À l'invite `›`, tapez `/key` pour enregistrer votre clé d'API, puis décrivez ce qui est cassé. `F1` affiche tous les
raccourcis. Ajoutez `--sandbox` pour que les commandes de l'agent restent dans un conteneur Docker. Relancez
l'installateur pour mettre à jour.

La page [Installation](docs-mend/start/install.fr.md) explique ce que fait l'installateur, et comment installer à la main.

## Limites actuelles

Juci est jeune, et certaines de ses fêlures ne sont pas encore refermées.

- **Les longues conversations encombrent le terminal.** Chaque étape affiche son raisonnement, sa commande et sa
  sortie : une longue session devient un mur de texte difficile à suivre.
- **La recherche dans le code et la compréhension de la tâche doivent progresser.** Lors d'un petit essai, du code
  que Juci disait réparé contenait encore des erreurs. La cause n'est pas encore connue : la façon de chercher dans
  le code, la lecture de la tâche, ou le modèle lui-même ; il faudra peut-être de meilleures consignes, ou un
  affinage (fine-tuning).
- **Pas encore testé en conditions réelles :**
  - **RAG** (recherche dans le dépôt) : la recherche a été mesurée hors ligne, mais pas dans une session complète
    avec un modèle.
  - **MCP** (documentation en ligne) : les appels fonctionnent seuls, mais n'ont pas été essayés lors d'une vraie
    réparation.
  - **Gestion de la mémoire** (compression des longues conversations) : pas encore exécutée avec un vrai modèle.
- **Pas encore de résultats d'évaluation.** L'évaluation SWE-bench prévue pour chaque fonctionnalité n'a pas été
  lancée.

Ceci n'est qu'une première version, et je continuerai à la réparer. Les contributions sont les bienvenues :
ouvrez une issue quand quelque chose casse, ou une pull request quand vous avez une agrafe à poser. Réparons
Qinglian ensemble, et rendons-le un jour aussi entier qu'au matin où il sortit du four.

## Lire la documentation

La documentation technique se trouve dans [`docs-mend/`](docs-mend/), lisible en Markdown. Pour la parcourir comme
un site (en anglais, chinois ou français) :

```bash
~/.local/share/juci/venv/bin/pip install mkdocs-material mkdocs-static-i18n
~/.local/share/juci/venv/bin/mkdocs serve -f mkdocs.mend.yml
```

Puis ouvrez <http://localhost:8000> ; la langue se choisit en haut à droite. `mkdocs build -f mkdocs.mend.yml`
écrit une copie statique dans `site-mend/`.

---

Juci est construit sur [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), de Kilian Lieret, Carlos E.
Jimenez et leurs contributeurs (licence MIT, voir [LICENSE.md](LICENSE.md)). Le README d'origine est conservé dans
[UPSTREAM_README.md](UPSTREAM_README.md).
