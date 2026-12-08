# School Manager

**School Manager** est une application web de gestion scolaire développée avec Python et le framework Django.

Elle permet de centraliser et de faciliter la gestion des informations relatives aux étudiants et aux enseignants grâce à une interface moderne et intuitive.

## Fonctionnalités

### Tableau de bord
- Affichage du nombre total d'étudiants.
- Affichage du nombre d'étudiants actifs.
- Affichage du nombre total d'enseignants.
- Navigation rapide entre les différentes sections.

### Gestion des étudiants
- Consultation de la liste des étudiants.
- Ajout de nouveaux étudiants.
- Consultation des profils.

### Gestion des enseignants
- Consultation de la liste des enseignants.
- Ajout de nouveaux enseignants.
- Consultation des profils.
- Modification des informations.
- Suppression avec confirmation.

### Authentification et permissions
- Connexion des utilisateurs.
- Protection des pages.
- Gestion des permissions d'accès.

## Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation |
| Django | Framework de développement web |
| HTML5 | Structure des pages |
| CSS3 | Mise en forme et design |
| SQLite | Gestion de la base de données |
| Git | Gestion des versions |
| GitHub | Hébergement du code source |

## Base de données

Le projet utilise **SQLite** comme système de gestion de base de données.

Le fichier de base de données est `db.sqlite3`. Il est généré à la racine du projet lors de l'application des migrations Django.

## Installation

### 1. Cloner le dépôt

```bash
git clone URL_DE_TON_DEPOT
```

### 2. Accéder au projet

```bash
cd school_manager
```

### 3. Créer un environnement virtuel

```bash
python -m venv venv
```

### 4. Activer l'environnement virtuel

Sous Windows :

```bash
venv\Scripts\activate
```

### 5. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 6. Appliquer les migrations

```bash
python manage.py migrate
```

### 7. Créer un compte administrateur

```bash
python manage.py createsuperuser
```

### 8. Démarrer le serveur

```bash
python manage.py runserver
```

Accéder à l'application depuis :

http://127.0.0.1:8000/

## Auteur

Projet réalisé par Merveille Divine NGOUMA KIEMET dans le cadre de l'apprentissage du développement web avec Python et Django.

**Nom du projet :** School Manager

---

*School Manager — Simplifier la gestion scolaire grâce au numérique.*