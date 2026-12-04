# MedFlow - Smart Medical Secretariat Documentation API & Déploiement

Plateforme complète de secrétariat médical intelligent comprenant une application mobile **Flutter** (14 écrans) et un serveur **FastAPI** (PostgreSQL, MinIO, JWT, Agent IA).

## 🚀 Démarrage Rapide Backend FastAPI

### 1. Installation des Dépendances
```bash
cd medflow-backend
pip install -r requirements.txt
pip install aiosqlite pytest-asyncio
```

### 2. Chargement des Données de Démonstration (Tunisie - DT)
```bash
python seed_data.py
```

### 3. Lancement du Serveur de Développement
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
- **Documentation Swagger Interactive**: `http://localhost:8000/docs`
- **ReDoc API Spec**: `http://localhost:8000/redoc`

---

## 📱 Démarrage de l'Application Flutter (14 Écrans)

```bash
cd mobile
flutter pub get
flutter run -d chrome  # ou windows, android, ios
```

---

## 🤖 Workflows Agent IA Inclus

1. **Workflow Prise de RDV**:
   - Patient demande un RDV -> Agent IA analyse créneaux -> Suggère Mardi 15:00 & Jeudi 10:30 -> Secrétaire valide -> Notification envoyée.

2. **Workflow Demande Document**:
   - Patient demande un certificat/ordonnance -> Agent transmet à Mme Sarah (Secrétaire) -> Traitement -> Notification patient.

3. **Workflow Gestion Dette & Rappels (DT)**:
   - Détection solde restant (ex: 40 DT sur consultation de 70 DT) -> Envoi rappels automatiques J-15, J-7, J-1 -> Notification mobile & email.

---

## 🧪 Tests Unitaires et d'Intégration (Pytest)

```bash
cd medflow-backend
python -m pytest -v
```

Tous les tests de l'authentification, de l'Agent IA, de la facturation et des rendez-vous s'exécutent avec succès.
