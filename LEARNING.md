# Journal d'apprentissage

## État d'avancement (4 décembre 2026)

### Mise en place (échéance : 3 décembre)
- [x] Dépôt git initialisé, premiers commits
- [x] Environnement Python avec `uv`
- [x] FastAPI avec `/health`
- [x] Un test `pytest` qui passe
- [x] Ollama avec `nomic-embed-text` et un modèle de génération
- [x] Dépôt public sur GitHub

### À venir
- [ ] Ingestion (≈ 10 déc.)
- [ ] MVP (16 déc.)
- [ ] Évaluation (20 déc.)
- [ ] Industrialisation (23 déc.)
- [ ] Ligne de CV (25 déc.)

## Notions apprises

### Modèles
- **Embedding** : transformation d'un texte en vecteur de nombres.
- **Espace vectoriel** : chaque modèle a le sien. Changer de modèle d'embedding impose de tout réindexer.
- **Mémoire unifiée** : sur puce Apple, CPU et GPU partagent la même RAM (16 Go ici), ce qui limite la taille des modèles.

### Environnement
- **Environnement virtuel** (`.venv`) : dépendances isolées par projet, comme `node_modules`.
- **`pyproject.toml`** : configuration et dépendances demandées, comme `package.json`.
- **Lockfile** (`uv.lock`) : versions exactes, commité pour des installations reproductibles.
- **`.gitignore`** : on exclut les secrets et ce qui est régénérable.

### API et tests
- **Health check** (`/health`) : permet à des outils (Docker, load balancer, supervision) de vérifier que le service est en vie.
- **`uvicorn`** : serveur qui reçoit les requêtes réseau et les transmet à l'application FastAPI.
- **`TestClient`** : appelle l'application directement en mémoire, sans serveur ni réseau.
- **`assert`** : fait échouer le test si la condition est fausse. `==` compare, `=` affecte.

### Python
- **Dictionnaire** : `{"status": "lively"}`. Sans guillemets, une clé est lue comme un nom de variable.
- **`set`** : `{"lively"}`, sans `:`, est un ensemble et non un objet JSON.
- **Import** : `from app.main import app` utilise un nom de module avec des points, pas un chemin de fichier.
- **Traceback** : se lit de bas en haut.
