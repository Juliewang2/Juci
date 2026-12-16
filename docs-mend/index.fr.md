---
hide:
  - navigation
  - toc
---

<div class="mend-hero" markdown>
![Sceau de Juci](assets/seal.svg)
<div markdown>
# Juci
<p class="mend-slogan">Brisé, mais pas jeté. Réparé, mais pas caché.</p>
<p class="mend-inscription">Quand le vase se fêle, on le garde.<br>On suit la ligne, on agrafe la fente,<br>et l'on verse l'eau pour prouver qu'il tient.</p>
</div>
</div>

<div class="grid cards mend-four" markdown>

-   :material-download-outline: **Premiers pas**

    ---

    Installer Juci, enregistrer une clé, réparer un premier bug.

    [:octicons-arrow-right-24: Installation](start/install.md)

-   :material-keyboard-outline: **Raccourcis et commandes**

    ---

    Toutes les touches et commandes slash, dans un seul tableau. Ou ++f1++ dans Juci.

    [:octicons-arrow-right-24: Raccourcis](use/shortcuts.md)

-   :material-bookshelf: **Bibliothèque de documentation**

    ---

    La documentation officielle de huit langages, sur votre machine, consultée avant de deviner.

    [:octicons-arrow-right-24: Bibliothèque](capabilities/knowledge-base.md)

-   :material-tune-variant: **Configuration**

    ---

    Ce qui est activé, comment le changer, et chaque réglage.

    [:octicons-arrow-right-24: Configuration](configure/index.md)

</div>

## Le bol et le réparateur

<div class="mend-prologue" markdown>
Un bol se brise. Le réparateur ne cache pas la blessure.<br>
Il suit la fêlure jusqu'au bout, pose ses agrafes une à une,<br>
puis remplit le bol d'eau.

Rien ne suinte. Le bol retourne sur la table, la fêlure toujours là,<br>
devenue une part de son histoire.

**Juci** traite le code de la même façon.
</div>

Juci est un agent de programmation pour votre terminal. Il lit la fêlure, la fait réapparaître pour s'en assurer,
la referme avec le moins de changements possible, puis lance les tests. Vous voyez chaque étape.
[Lire son histoire](story.md).

```mermaid
flowchart LR
    A[Observer<br/>lire l'erreur] --> B[Reproduire<br/>refaire la fêlure]
    B --> C[Localiser<br/>trouver la fêlure]
    C --> D[Comprendre<br/>pourquoi elle s'est fendue]
    D --> E[Réparer<br/>de petites retouches]
    E --> F[Vérifier<br/>verser l'eau]
    F -- fuit encore --> C
```

## Ce qu'il sait faire

| Vous voulez | Juci utilise | Lire |
|---|---|---|
| corriger un bug ou un test qui échoue | la boucle de l'agent, avec votre accord avant chaque commande | [Première réparation](start/first-mend.md) |
| vérifier une syntaxe ou une API | la bibliothèque de documentation locale | [Bibliothèque](capabilities/knowledge-base.md) |
| consulter une bibliothèque sans documentation locale | la documentation en ligne via MCP (Context7) | [Documentation en ligne](capabilities/online-docs.md) |
| circuler dans un grand projet Python | `find_def`, `find_refs`, `view`, `py_outline` | [Navigation dans le code](capabilities/navigation.md) |
| garder les longues sessions sobres | sorties longues sur disque, compression du contexte | [Longues sorties, longues sessions](capabilities/context.md) |

## Démarrer en une ligne

=== "PowerShell"

    ```powershell
    cd E:\chemin\vers\votre\projet
    mend
    ```

=== "WSL / Linux"

    ```bash
    cd ~/votre/projet
    mend
    ```

Puis décrivez ce qui est cassé après l'invite `›`.

---

Juci est construit sur [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) (licence MIT).
