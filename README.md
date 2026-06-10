# 📊 Analyser les ventes d’une PME

![Status](https://img.shields.io/badge/status-WIP%20%2F%20Prototype-orange)
![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite)
![Docker](https://img.shields.io/badge/Docker%20Compose-2-2496ED?logo=docker)

Formation Data Engineer (Wild code school & Simplon)

## Stack

- **Python 3.12** — traitement et analyse des données
- **SQLite** — base de données légère et portable
- **Docker Compose** — orchestration des services

---

## Prérequis

- [Docker](https://www.docker.com/) & Docker Compose installés
- Fichier `.env` configuré (voir ci-dessous)

---

## Installation & lancement

### 1. Cloner le dépôt

```bash
git clone https://github.com/vflonbeulin/analyse-ventes-pme.git
cd analyse-ventes-pme
```

### 2. Configurer les variables d'environnement
 
Copier le fichier d'exemple et l'adapter si besoin :
 
```bash
cp .env.example .env
```

### 3. Lancer les services

```bash
docker compose up --build
```

Les deux services s'exécutent dans cet ordre :

1. **sqlite** — initialise la base de données via `init.sql`
2. **app** — lance le pipeline Python une fois la base prête

### 4. Réinitialiser la base de données

Pour repartir d'une base vide (supprime le volume) :

```bash
docker compose down --volumes
```

---

## Livrables du projet

```
.
├── architecture.png    # Le schéma de l’architecture conçu
├── mcd.png             # Le schéma des données
├── Dockerfile          # Image Python de l'application
├── compose.yaml        # Orchestration Docker
├── main.py             # Le script d'exécution pour la collecte, transformation, et import des données
├── init.sql            # Schéma initial de la base de données
├── requests.sql        # Réponses aux questions clés sur les ventes de l'entreprise
├── results.png         # les résultats d’analyse obtenus
├── requirements.txt    # Dépendances Python 
├── .env.example        # Modèle de configuration (versionné)
└── .env                # Variables d'environnement (non versionné)
```

---

## Connexion à la base de données

Pour inspecter la base pendant que le conteneur sqlite tourne :

```bash
docker exec -it sqlite_service sqlite3 /data/database.db
```

---

## Exemples de requêtes SQL

```sql
-- Lister les tables disponibles
.tables

-- Voir les produits
SELECT * FROM product;
```

---


