# Journal d'apprentissage

## État d'avancement (9 décembre 2026)

### Mise en place (échéance : 3 décembre) : terminée
- [x] Dépôt git initialisé, premiers commits
- [x] Environnement Python avec `uv`
- [x] FastAPI avec `/health`
- [x] Un test `pytest` qui passe
- [x] Ollama avec `nomic-embed-text` et un modèle de génération
- [x] Dépôt public sur GitHub

### Ingestion (échéance : ≈ 10 décembre) : en cours
- [x] Extraction du texte de chaque page d'un PDF, avec fichier et numéro de page
- [x] Extraction de tous les PDF d'un dossier
- [x] Test de l'extraction d'un PDF
- [ ] Test de l'extraction d'un dossier (avec deux PDF fabriqués)
- [ ] Chunking (découpage en morceaux avec chevauchement) et ses tests
- [ ] Embeddings avec `nomic-embed-text`
- [ ] Stockage

### À venir
- [ ] MVP (16 déc.)
- [ ] Évaluation (20 déc.)
- [ ] Industrialisation (23 déc.)
- [ ] Ligne de CV (25 déc.)

## Notions apprises

### Modèles
- **Embedding** : transformation d'un texte en vecteur de nombres.
- **Espace vectoriel** : chaque modèle a le sien. Changer de modèle d'embedding impose de tout réindexer.
- **Mémoire unifiée** : sur puce Apple, CPU et GPU partagent la même RAM (16 Go ici), ce qui limite la taille des modèles.
- **`nomic-embed-text`** : modèle de texte uniquement, surtout anglais. Les images des documents sont ignorées.
- **LangChain / LangGraph** : des frameworks d'orchestration, pas des producteurs d'embeddings. Écartés pour ce projet afin de comprendre chaque étape.

### Environnement
- **Environnement virtuel** (`.venv`) : dépendances isolées par projet, comme `node_modules`.
- **`pyproject.toml`** : configuration et dépendances demandées, comme `package.json`.
- **Lockfile** (`uv.lock`) : versions exactes, commité pour des installations reproductibles.
- **`.gitignore`** : on exclut les secrets et ce qui est régénérable. Attention au nom du dossier de données (`data/`, pas `datas/`).
- **`uv run`** : exécute une commande dans `.venv`. `python3` seul utilise le Python du système, sans les paquets du projet.

### API et tests
- **Health check** (`/health`) : permet à des outils (Docker, load balancer, supervision) de vérifier que le service est en vie.
- **`uvicorn`** : serveur qui reçoit les requêtes réseau et les transmet à l'application FastAPI.
- **`TestClient`** : appelle l'application directement en mémoire, sans serveur ni réseau.
- **`assert`** : instruction qui fait échouer le test si la condition est fausse. `==` compare, `=` affecte.
- **Test unitaire** : appelle directement une fonction, sans serveur. On connaît la réponse attendue à l'avance.
- **`tmp_path`** : dossier temporaire fourni par `pytest`. Le test fabrique son propre PDF car `data/` n'existe pas sur la CI.
- **Arrange, Act, Assert** : préparer, agir, vérifier.

### Python
- **Dictionnaire** : `{"status": "lively"}`. Sans guillemets, une clé est lue comme un nom de variable.
- **`set`** : `{"lively"}`, sans `:`, est un ensemble et non un objet JSON.
- **Import** : `from app.main import app` utilise un nom de module avec des points, pas un chemin de fichier.
- **Traceback** : se lit de bas en haut.
- **Type hints** : `def f(pdf_path: Path) -> list[dict]` documente les types mais n'est pas vérifié à l'exécution.
- **`enumerate(x, start=1)`** : donne des paires `(numéro, élément)`. On les déballe avec deux variables : `for number, page in ...`.
- **`append` et `extend`** : `append` ajoute un élément (une liste ajoutée devient une liste dans la liste), `extend` ajoute les éléments d'une autre liste.
- **`sorted`** : renvoie une liste triée. Rend l'ordre des fichiers reproductible.
- **`Path`** : `.name` donne le nom du fichier avec l'extension ; `Path("data")` convertit un texte en `Path`.
- **`if __name__ == "__main__":`** : le bloc ne s'exécute que si le fichier est lancé directement, pas s'il est importé.
- **Chemin relatif et chemin absolu** : un chemin relatif dépend du dossier courant. Ne jamais coder un chemin absolu dans le code (il casse sur une autre machine et expose le nom d'utilisateur).
- **Variable globale** : à éviter. Une fonction qui crée et renvoie sa liste est plus simple à tester.

### Débogage

#### Bug : `extract_corpus` renvoie une liste vide
- **Symptôme** : le résultat était `[]` et la boucle ne s'exécutait jamais.
- **Diagnostic** : des `print` placés dans les fonctions et dans la boucle ont montré qu'on n'entrait jamais dans la boucle. Un chemin complet fonctionnait.
- **Cause** : le chemin relatif `"data"` dépend du dossier courant. Lancé depuis un autre dossier, il pointe vers un dossier inexistant, et `glob` renvoie zéro résultat sans lever d'erreur.
- **Leçon** : lancer depuis la racine avec `uv run python -m rag.ingestion`. À prévoir : un dossier vide ou inexistant ne doit pas passer inaperçu.
