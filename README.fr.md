<div align="center"><a name="readme-top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/banner-dark.svg">
  <img src="assets/readme/banner-light.svg" alt="Juci : brisé, mais pas jeté. Réparé, mais pas caché." width="100%">
</picture>

<a href="README.md">English</a> · <a href="README.zh.md">中文</a> · <b>Français</b> · <a href="docs-mend/index.fr.md">Documentation</a> · <a href="docs-mend/story.fr.md">L'histoire</a>

<img src="https://img.shields.io/badge/python-3.10%2B-1e3a6e?style=flat-square&logo=python&logoColor=white&labelColor=0e1626" alt="Python 3.10+">
<img src="https://img.shields.io/badge/license-MIT-2b4c7e?style=flat-square&labelColor=0e1626" alt="Licence MIT">
<img src="https://img.shields.io/badge/built%20on-mini--swe--agent-3d5a8c?style=flat-square&labelColor=0e1626" alt="Construit sur mini-swe-agent">
<img src="https://img.shields.io/badge/sandbox-Docker-5f7fa8?style=flat-square&logo=docker&logoColor=white&labelColor=0e1626" alt="Bac à sable Docker">
<img src="https://img.shields.io/badge/docs-EN%20%C2%B7%20%E4%B8%AD%E6%96%87%20%C2%B7%20FR-6f9a9a?style=flat-square&labelColor=0e1626" alt="Documentation en anglais, chinois et français">
<img src="https://img.shields.io/badge/status-first%20version-8a9bb0?style=flat-square&labelColor=0e1626" alt="Première version">

<sub>Un agent de programmation pour votre terminal, nommé d'après le 锔瓷 (<i>jū cí</i>), l'art chinois ancien de réparer la porcelaine avec des agrafes.</sub>

<br><br>

<img src="assets/readme/terminal.svg" alt="Une session Juci : il lit le code, reproduit le bug, fait une petite retouche, et les tests passent." width="92%">

</div>

<details>
<summary><kbd>Sommaire</kbd></summary>

- [Le bol](#le-bol)
- [Ce qu'il sait faire](#ce-quil-sait-faire)
- [Démarrer](#démarrer)
- [Documentation](#documentation)
- [Limites actuelles](#limites-actuelles)
- [Réparer Qinglian ensemble](#réparer-qinglian-ensemble)

</details>

## Le bol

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

Le bol a un nom, Qinglian (青莲, *lotus bleu*), et une histoire : né vers 1430 dans les fours impériaux de
Jingdezhen, fêlé lors de la chute de Pékin en 1644, sauvé par un réparateur ambulant.
[Lire son histoire](docs-mend/story.fr.md).

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-retour%20en%20haut-1e3a6e?style=flat-square" alt="Retour en haut"></a></div>

## Ce qu'il sait faire

<table>
<tr>
<td width="50%" valign="top">

<b>问 &nbsp;Il demande avant d'agir</b><br>
Chaque commande attend votre <kbd>Entrée</kbd>. Une phrase la remplace par une autre consigne. Les commandes
risquées demandent toujours, et <kbd>Ctrl</kbd>+<kbd>C</kbd> met en pause à tout moment.

</td>
<td width="50%" valign="top">

<b>书 &nbsp;Il lit d'abord le manuel</b><br>
La documentation officielle de Python, SWI-Prolog, JavaScript, TypeScript, Rust, C, C++ et R est sur votre
machine. L'agent la consulte avant de deviner.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<b>网 &nbsp;Il cherche en ligne</b><br>
Pour ce qui n'est pas sur votre machine, comme MATLAB, il interroge Context7 via MCP et lit la documentation à
jour.

</td>
<td width="50%" valign="top">

<b>箱 &nbsp;Il travaille dans un bac à sable</b><br>
Avec <code>--sandbox</code>, chaque commande s'exécute dans un conteneur Docker qui ne voit que votre projet.
Laissez-le travailler seul, sans inquiétude.

</td>
</tr>
<tr>
<td width="50%" valign="top">

<b>键 &nbsp;Une touche pour tout</b><br>
<kbd>F1</kbd> liste tous les raccourcis. <code>/model</code> change de modèle, <code>/key</code> enregistre et
teste une clé, <code>/docs</code> montre la bibliothèque.

</td>
<td width="50%" valign="top">

<b>钉 &nbsp;Des réparations petites et honnêtes</b><br>
Il reproduit le bug, remonte à sa cause, change le moins possible, et lance les tests. Chaque étape est à
l'écran.

</td>
</tr>
</table>

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-retour%20en%20haut-1e3a6e?style=flat-square" alt="Retour en haut"></a></div>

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

À l'invite `›`, tapez `/key` pour enregistrer votre clé d'API, puis décrivez ce qui est cassé. Relancez
l'installateur pour mettre à jour.

<details>
<summary>D'autres façons de démarrer</summary>

```bash
mend --sandbox          # les commandes s'exécutent dans un conteneur Docker qui ne voit que ce dossier
mend -y                 # ne plus demander avant chaque commande (les risquées demandent toujours)
mend -t "pytest fails in tests/test_dates.py, fix it"
mend -m openai/gpt-5.4  # un autre modèle pour cette fois
```

La page [Installation](docs-mend/start/install.fr.md) explique ce que fait l'installateur, et comment installer à la
main.

</details>

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-retour%20en%20haut-1e3a6e?style=flat-square" alt="Retour en haut"></a></div>

## Documentation

<table>
<tr>
<td width="50%" align="center"><img src="assets/readme/docs-home-light.png" alt="Accueil de la documentation, thème porcelaine"><br><sub>Porcelaine, le jour</sub></td>
<td width="50%" align="center"><img src="assets/readme/docs-story-dark.png" alt="La page de l'histoire, thème glaçure de nuit"><br><sub>Glaçure de nuit, chapitres chauds et froids</sub></td>
</tr>
</table>

La documentation se trouve dans [`docs-mend/`](docs-mend/), en anglais, chinois et français : installation, chaque
raccourci, chaque fonctionnalité, chaque réglage, et l'histoire du bol. Elle se lit en Markdown, ou comme un site :

```bash
~/.local/share/juci/venv/bin/pip install mkdocs-material mkdocs-static-i18n
~/.local/share/juci/venv/bin/mkdocs serve -f mkdocs.mend.yml
```

Puis ouvrez <http://localhost:8000> ; la langue se choisit en haut à droite.

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-retour%20en%20haut-1e3a6e?style=flat-square" alt="Retour en haut"></a></div>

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

## Réparer Qinglian ensemble

Ceci n'est qu'une première version, et je continuerai à la réparer. Les contributions sont les bienvenues :
ouvrez une issue quand quelque chose casse, ou une pull request quand vous avez une agrafe à poser. Réparons
Qinglian ensemble, et rendons-le un jour aussi entier qu'au matin où il sortit du four.

<div align="right"><a href="#readme-top"><img src="https://img.shields.io/badge/-retour%20en%20haut-1e3a6e?style=flat-square" alt="Retour en haut"></a></div>

---

<div align="center"><sub>

Juci est construit sur [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), de Kilian Lieret, Carlos E.
Jimenez et leurs contributeurs · [Licence MIT](LICENSE.md) · [README d'origine](UPSTREAM_README.md)

</sub></div>
