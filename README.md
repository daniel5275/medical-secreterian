# MedFlow – Plateforme Intelligente de Secrétariat Médical

**MedFlow** est une plateforme numérique de secrétariat médical intelligent conçue pour simplifier la gestion administrative des cabinets médicaux, améliorer la communication avec les patients et automatiser plusieurs tâches quotidiennes grâce à l'intelligence artificielle.

Le projet repose sur une application mobile développée avec **Flutter** et un serveur Backend développé avec **FastAPI**.

---

## Table des matières

- [1. Présentation du projet](#1-présentation-du-projet)
- [2. Fonctionnalités principales](#2-fonctionnalités-principales)
- [3. Technologies utilisées](#3-technologies-utilisées)
- [4. Architecture du projet](#4-architecture-du-projet)
- [5. Prérequis](#5-prérequis)
- [6. Installation du Backend](#6-installation-du-backend)
- [7. Installation de l'application mobile](#7-installation-de-lapplication-mobile)
- [8. Documentation de l'API](#8-documentation-de-lapi)
- [9. Workflows de l'assistant IA](#9-workflows-de-lassistant-ia)
- [10. Tests](#10-tests)
- [11. Déploiement](#11-déploiement)
- [12. À propos de MedFlow](#12-à-propos-de-medflow)

---

## 1. Présentation du projet

MedFlow est une solution centralisée permettant de digitaliser et d'optimiser les principales activités administratives d'un secrétariat médical.

La plateforme comprend :

- Une application mobile Flutter composée de 14 écrans.
- Une API REST développée avec FastAPI.
- Une base de données PostgreSQL.
- Un système de stockage de fichiers avec MinIO.
- Un mécanisme d'authentification basé sur JWT.
- Des fonctionnalités intelligentes basées sur des workflows d'intelligence artificielle.

## 2. Fonctionnalités principales

### 2.1. Gestion des patients

- Gestion des informations des patients.
- Centralisation des données administratives.
- Consultation des informations des patients.

### 2.2. Gestion des rendez-vous

- Création et gestion des rendez-vous.
- Suivi des demandes de rendez-vous.
- Assistance à la planification des consultations.

### 2.3. Gestion des documents médicaux

- Réception des demandes de documents.
- Suivi du traitement des demandes.
- Gestion et stockage des documents.

### 2.4. Facturation et paiements

- Gestion des factures.
- Suivi des paiements.
- Gestion des soldes restants.
- Gestion financière en dinars tunisiens (DT).

### 2.5. Notifications et rappels

- Notifications liées aux rendez-vous.
- Rappels de paiement.
- Communication avec les patients.

### 2.6. Assistant intelligent

- Assistance à la prise de rendez-vous.
- Traitement des demandes administratives.
- Aide au suivi des paiements.
- Automatisation de certains workflows.

---

## 3. Technologies utilisées

| Composant | Technologies |
|---|---|
| Application mobile | Flutter, Dart |
| Backend | Python, FastAPI |
| Base de données | PostgreSQL |
| Stockage de fichiers | MinIO |
| Authentification | JWT |
| Documentation API | Swagger UI, ReDoc |
| Tests | Pytest |
| Intelligence artificielle | Workflows IA |

---

## 4. Architecture du projet

```text
MedFlow/
│
├── medflow-backend/
│   ├── app/
│   │   └── main.py
│   ├── seed_data.py
│   ├── requirements.txt
│   └── tests/
│
├── mobile/
│   ├── lib/
│   ├── android/
│   ├── ios/
│   └── pubspec.yaml
│
└── README.md
```

*Cette structure présente les principaux dossiers du projet. Des fichiers et sous-dossiers supplémentaires peuvent être présents.*

---

## 5. Prérequis

Avant de démarrer le projet, il est nécessaire d'installer :

- Python 3.10 ou une version ultérieure.
- Flutter SDK.
- Dart SDK.
- PostgreSQL.
- MinIO (pour les fonctionnalités de stockage).
- Git.

---

## 6. Installation du Backend

### Étape 1 : Accéder au dossier Backend

```bash
cd medflow-backend
```

### Étape 2 : Créer un environnement virtuel

```bash
python -m venv venv
```

Activation sous Windows :

```bash
venv\Scripts\activate
```

Sous Linux / macOS :

```bash
source venv/bin/activate
```

### Étape 3 : Installer les dépendances

```bash
pip install -r requirements.txt
pip install aiosqlite pytest-asyncio
```

### Étape 4 : Configurer les variables d'environnement

Créer un fichier `.env` dans le dossier Backend et renseigner les paramètres nécessaires à la configuration de la base de données, de JWT, de MinIO et des services IA.

Exemple de configuration :

```env
DATABASE_URL=postgresql://username:password@localhost:5432/medflow
JWT_SECRET_KEY=your_secret_key
MINIO_ENDPOINT=localhost:9000
```

**Important :**
- Remplacer les valeurs d'exemple par les paramètres de votre environnement.
- Ne jamais publier les mots de passe, clés secrètes ou clés API sur GitHub.
- Vérifier que les services nécessaires sont correctement configurés.

### Étape 5 : Charger les données de démonstration

```bash
python seed_data.py
```

Cette commande permet de charger les données de démonstration utilisées pour le développement et les tests.

### Étape 6 : Lancer le serveur Backend

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Le serveur sera accessible à l'adresse :

```text
http://localhost:8000
```

---

## 7. Installation de l'application mobile

### Étape 1 : Accéder au dossier Mobile

```bash
cd mobile
```

### Étape 2 : Installer les dépendances Flutter

```bash
flutter pub get
```

### Étape 3 : Exécuter l'application

Pour Chrome :

```bash
flutter run -d chrome
```

Pour Windows :

```bash
flutter run -d windows
```

Pour Android :

```bash
flutter run
```

**Remarque :** Le Backend doit être démarré et l'adresse de l'API doit être correctement configurée dans l'application mobile.

Pour utiliser un appareil Android physique, il faut utiliser l'adresse IP locale de l'ordinateur au lieu de `localhost`.

---

## 8. Documentation de l'API

MedFlow utilise FastAPI pour fournir une documentation interactive des endpoints disponibles.

Après le démarrage du serveur, les interfaces suivantes sont accessibles :

| Documentation | Adresse |
|---|---|
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |

Ces interfaces permettent de :

- Consulter les endpoints de l'API.
- Examiner les paramètres des requêtes.
- Visualiser les structures des réponses.
- Tester les opérations disponibles.

---

## 9. Workflows de l'assistant IA

La plateforme intègre des workflows intelligents destinés à faciliter certaines opérations administratives.

### 9.1. Workflow de prise de rendez-vous

1. Le patient effectue une demande de rendez-vous.
2. L'assistant IA analyse les créneaux disponibles.
3. Des horaires adaptés sont proposés.
4. Le secrétaire valide le rendez-vous.
5. Une notification est envoyée au patient.

**Exemples de créneaux proposés :**
- Mardi à 15h00.
- Jeudi à 10h30.

### 9.2. Workflow de demande de documents

1. Le patient demande un document médical.
2. La demande est transmise au secrétariat.
3. Le secrétaire traite la demande.
4. Le patient reçoit une notification concernant le traitement de sa demande.

### 9.3. Workflow de gestion des dettes et des rappels

1. Identification des soldes impayés.
2. Calcul du montant restant à payer.
3. Planification des rappels de paiement.
4. Envoi de notifications aux patients.

**Exemple :**

| Description | Montant |
|---|---:|
| Montant de la consultation | 70 DT |
| Montant payé | 30 DT |
| Solde restant | 40 DT |

**Calendrier des rappels :**
- J-15 : Premier rappel.
- J-7 : Deuxième rappel.
- J-1 : Dernier rappel.

---

## 10. Tests

Le Backend utilise **Pytest** pour les tests unitaires et d'intégration.

Pour exécuter les tests :

```bash
cd medflow-backend
python -m pytest -v
```

Les tests concernent notamment les modules suivants :

- Authentification.
- Gestion des rendez-vous.
- Facturation.
- Fonctionnalités liées à l'assistant IA.

Les résultats dépendent de la configuration de l'environnement et de la disponibilité des services nécessaires.

---

## 11. Déploiement

Pour un déploiement dans un environnement de production, plusieurs éléments doivent être pris en compte :

- Configuration sécurisée des variables d'environnement.
- Utilisation d'une base de données PostgreSQL opérationnelle.
- Configuration du stockage MinIO.
- Sécurisation des communications avec HTTPS.
- Protection des informations sensibles.
- Utilisation d'un serveur ASGI adapté à la production.
- Génération et distribution de l'application Flutter pour la plateforme cible.

---

## 12. À propos de MedFlow

MedFlow est une plateforme intelligente de gestion du secrétariat médical qui vise à digitaliser et optimiser les processus administratifs des établissements de santé.

Grâce à l'intégration des technologies modernes et de l'intelligence artificielle, MedFlow propose une approche centralisée pour la gestion des patients, des rendez-vous, des documents médicaux et des paiements.

**Objectif principal :** Simplifier les opérations administratives, améliorer l'expérience des patients et favoriser une gestion médicale plus efficace.

---

**MedFlow – L'intelligence au service de la gestion médicale.**
