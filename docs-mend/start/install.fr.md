# Installation

Juci fonctionne sous Linux. Sous Windows, il tourne dans WSL, et un petit raccourci permet de le lancer depuis
PowerShell.

## L'installateur

Téléchargez ou clonez le dépôt, puis :

=== "Windows"

    Double-cliquez sur **`install.bat`**, ou lancez-le dans un terminal.

    Il vérifie que WSL est prêt (sinon, il vous dit de lancer `wsl --install`), installe Juci dans WSL et crée
    `%LOCALAPPDATA%\Microsoft\WindowsApps\mend.cmd` : `mend` fonctionne alors dans toute nouvelle fenêtre PowerShell
    ou cmd.

=== "Linux, macOS, WSL"

    ```bash
    ./install.sh            # demande pour la bibliothèque de documentation
    ./install.sh --docs     # la télécharge sans demander
    ./install.sh --no-docs  # la saute
    ```

Les deux font les mêmes trois choses :

1. créer un environnement Python dans `~/.local/share/juci/venv` et y installer Juci ;
2. placer la commande `mend` dans `~/.local/bin` ;
3. télécharger la bibliothèque de documentation, si vous le voulez (environ 84 Mo, quelques minutes).

Relancez l'installateur pour mettre à jour. `JUCI_HOME` et `JUCI_BIN` changent les emplacements.

## À la main

Les étapes ci-dessous font ce que fait l'installateur, une à une.

### 1. Récupérer le code et préparer Python

Il faut Python 3.10 ou plus récent, et `git`.

```bash
git clone <votre dépôt Juci> juci
cd juci
python3 -m venv ~/.local/share/juci/venv
~/.local/share/juci/venv/bin/pip install -e ".[miniplus]"
```

L'option `miniplus` ajoute les deux paquets utilisés par les fonctionnalités facultatives : `bm25s` (recherche)
et `mcp` (documentation en ligne).

Vérification :

```bash
~/.local/share/juci/venv/bin/mend --help
```

### 2. Lancer `mend` depuis PowerShell (Windows)

Au choix ; la seconde fonctionne aussi dans `cmd`.

=== "Profil PowerShell"

    Ajoutez cette ligne au fichier désigné par `$PROFILE.CurrentUserAllHosts` (créez-le si besoin) :

    ```powershell
    function mend { wsl.exe --cd "$((Get-Location).ProviderPath)" -e /home/<vous>/.local/share/juci/venv/bin/mend @args }
    ```

=== "Un fichier .cmd dans le PATH"

    Enregistrez sous `%LOCALAPPDATA%\Microsoft\WindowsApps\mend.cmd` :

    ```bat
    @wsl.exe --cd "%CD%" -e /home/<vous>/.local/share/juci/venv/bin/mend %*
    ```

Ouvrez une nouvelle fenêtre PowerShell et tapez `mend`. Juci travaille dans le dossier d'où vous le lancez : un
dossier Windows comme `E:\projet` se voit dans WSL comme `/mnt/e/projet`.

### 3. Télécharger la bibliothèque de documentation (facultatif)

```bash
cd juci
~/.local/share/juci/venv/bin/python -m miniplus.knowledge.fetch python prolog javascript typescript rust c cpp r
```

Environ 84 Mo de documentation officielle sont placés dans `~/.config/mend/docs`. Relancez la commande plus tard
pour mettre à jour. Voir [Bibliothèque de documentation](../capabilities/knowledge-base.md).

!!! tip "Ensuite"
    [Première réparation](first-mend.md) : enregistrer votre clé d'API et corriger un bug.
