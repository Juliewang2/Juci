# FAQ

**Juci modifie-t-il mes fichiers ?**
Oui, c'est son travail, mais seulement dans le dossier d'où il est lancé, et seulement après votre ++enter++ (sauf
si vous avez choisi `/y`). Utilisez git pour relire et annuler.

**Quels langages gère-t-il ?**
Tous : l'agent utilise le shell. La bibliothèque de documentation couvre Python, SWI-Prolog, JavaScript, TypeScript,
Rust, C, C++ et R ; les commandes de navigation ne comprennent que Python.

**Puis-je utiliser un autre modèle ?**
Oui. `/model openai/gpt-5.4`, `/model gemini/<modèle>`, etc., puis `/key`.

**Combien coûte une correction ?**
Cela dépend du modèle et du bug. Une petite correction avec un petit modèle coûte en général quelques centimes. La
ligne d'étape et `/cost` l'affichent en direct, et une exécution s'arrête à 3 $ sauf réglage contraire.

**Puis-je ajouter ma propre documentation ?**
Oui. Créez un dossier dans `~/.config/mend/docs/` avec des fichiers `.md`, `.rst` ou `.txt`.

**Quel lien entre Juci et mini-swe-agent ?**
Juci est construit dessus. La boucle de l'agent est celle de mini-swe-agent, inchangée ; Juci ajoute des
fonctionnalités facultatives et son propre terminal. Toutes désactivées (`mend --bare`), l'agent se comporte comme
mini-swe-agent.

**Pourquoi la porcelaine ?**
Parce que le métier est le même : trouver la fêlure, la refermer avec le moins possible, et vérifier qu'elle tient.
