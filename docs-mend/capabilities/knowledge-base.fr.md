# Bibliothèque de documentation

Quand l'agent hésite sur la syntaxe d'un langage ou sur un appel de bibliothèque, il peut lire la documentation
officielle sur votre machine au lieu de deviner.

## Contenu

Téléchargée en une commande (voir plus bas) dans `~/.config/mend/docs`, un dossier par bibliothèque :

| Bibliothèque | Source | Fichiers |
|---|---|---|
| `python` | docs.python.org, édition texte (dernière 3.x) | 553 |
| `prolog` | manuel de référence SWI-Prolog, une section par prédicat | 44 |
| `javascript` | référence et guide JavaScript de MDN | 1350 |
| `typescript` | manuel et référence TypeScript | 135 |
| `rust` | The Rust Book, Rust by Example, The Rust Reference | 431 |
| `c` | référence C de cppreference.com | 626 |
| `cpp` | référence C++ de cppreference.com | 6010 |
| `r` | manuels R et pages d'aide de base, stats, utils, graphics, grDevices, methods | 1169 |

La documentation de MATLAB ne se télécharge pas ; Juci la trouve [en ligne](online-docs.md).

## Usage par l'agent

```text
docs_search [--lib <bibliothèque>] <question ou mots-clés>
docs_read <bibliothèque> <fichier> [ligne]
```

```text
$ docs_search --lib prolog findall
[prolog] builtin.md:11557  Built-in Predicates › Finding all Solutions to a Goal › findall/3(+Template, :Goal, -Bag)
##### findall/3(+Template, :Goal, -Bag)

Create a list of the instantiations Template gets successively on backtracking over Goal ...
```

- Jusqu'à 5 sections par recherche, chacune coupée à 900 caractères, à partir de la ligne la plus pertinente.
- `docs_read` affiche 150 lignes numérotées d'un fichier, à partir de la ligne donnée.
- Sans résultat, ou si la bibliothèque manque, la réponse suggère `search_online` (si la documentation en ligne
  est activée).
- L'agent sait quelles bibliothèques existent. Si le dossier est vide, les commandes ne sont pas proposées.

## Ajouter ou mettre à jour

```bash
python -m miniplus.knowledge.fetch                 # lister les sources
python -m miniplus.knowledge.fetch python cpp      # en télécharger ou rafraîchir certaines
```

À lancer depuis le dépôt Juci, avec le Python de Juci. Chaque exécution remplace le dossier de la bibliothèque.

Vos propres documents fonctionnent aussi : créez un dossier dans `~/.config/mend/docs/` et mettez-y des fichiers
`.md`, `.rst` ou `.txt`, dans les sous-dossiers que vous voulez. Le nom du dossier devient celui de la bibliothèque.

## Comment on y cherche

- Les fichiers sont coupés aux titres : titres Markdown `#`, titres soulignés reStructuredText, et titres soulignés
  de la documentation Sphinx en texte. Un `#` dans un bloc ` ``` ` n'est pas un titre.
- Le `title:` de l'en-tête YAML d'une page nomme sa section principale (toutes les pages MDN s'appellent `index.md`).
- Les sections de plus de 1500 caractères environ sont recoupées aux lignes vides.
- La recherche est un BM25 sur le chemin, la suite de titres et le texte. `getUserName` et `get_user_name`
  correspondent tous deux à *get user name*.
- L'index d'une bibliothèque se construit à sa première recherche dans la session (0,3 à 4 secondes), puis il est
  réutilisé.

!!! note "Réglages"
    `agent.docs.dir`, `chunk_chars`, `max_results`, `result_chars` : voir la
    [Référence des réglages](../configure/reference.md#docs).
