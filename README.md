# AgroScan API

Application de détection de maladies des plantes par intelligence artificielle.
Architecture Django REST Framework (backend) + Next.js (landing page).

> ### ⚠️ Deux choses à corriger avant de reprendre ce dépôt
>
> **`db.sqlite3` est versionné.** Le fichier est suivi par git et donc public. Il contient
> quatre comptes dans `auth_app_user`, dont un superutilisateur, avec leurs empreintes de
> mot de passe `pbkdf2_sha256`. Les adresses sont en `@example.com`, donc aucune donnée
> personnelle réelle n'est exposée, mais une empreinte publiée se casse hors ligne à loisir :
> si ce mot de passe sert ailleurs, il est à changer. À retirer du suivi
> (`git rm --cached db.sqlite3`) et à ajouter au `.gitignore`, qui couvre déjà `.env` mais
> pas les bases. Le fichier restera dans l'historique tant que celui-ci n'est pas réécrit.
>
> **Le moteur de base de données annoncé ne correspond pas au dépôt.** `settings.py`
> configure MySQL (`agroscan_db` sur `localhost:3306`, utilisateur `root` sans mot de passe)
> alors qu'un `db.sqlite3` traîne à la racine. L'un des deux est un reste.

---

## Stack technique

| Couche | Technologies |
|--------|-------------|
| Backend | Django 5.2, Django REST Framework, SimpleJWT |
| Base de données | MySQL (`agroscan_db`) |
| Modèle IA | Service Python externe sur `http://localhost:8001/predict` |
| Frontend | Next.js 16, React 19, Tailwind CSS v4, shadcn/ui, Framer Motion |
| Authentification | JWT dual-token (access 24h + refresh 7j avec blacklist) |
| Media | Dossier `media/` servi par Django en développement |

---

## Structure du projet

```
agroscan_api/
├── agroscanapi/          → configuration Django (settings, urls, wsgi)
├── auth_app/             → authentification : register, login, OTP, reset mdp
├── plantes/              → catalogue plantes + catégories
├── disease_app/          → catalogue maladies (38 classes IA)
├── treatment_app/        → traitements associés aux maladies
├── garden_app/           → jardins et plantes utilisateur (UserPlant)
├── prediction_app/       → endpoint IA principal (POST /api/predictions/predict/)
├── diagnostic_app/       → historique des diagnostics
├── plantimage_app/       → galerie images des plantes
├── weather/              → données météo mock
├── scan_app/             → modèle SyncedScanResult (pas d'endpoint actif)
├── ai/                   → service IA local commenté (non utilisé)
├── media/                → fichiers uploadés (plantes, maladies, prédictions...)
└── frontend/             → landing page Next.js (présentation de l'API)
```

---

## Lancer le projet

### Backend Django

```bash
# Créer et activer l'environnement virtuel
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

# Installer les dépendances
pip install -r requirements.txt

# Appliquer les migrations
python manage.py migrate

# Lancer le serveur
python manage.py runserver
# → http://localhost:8000
```

### Service IA (requis pour les prédictions)

Le modèle IA doit tourner sur `http://localhost:8001`.
Endpoint attendu : `POST /predict` — reçoit une image, retourne `predicted_label` et `confidence`.

### Frontend Next.js

```bash
cd frontend
pnpm install
pnpm dev
# → http://localhost:3000
```

---

## Variables d'environnement

Créer un fichier `.env` à la racine du projet :

```env
# Django
SECRET_KEY=votre_clé_secrète
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Base de données
DB_NAME=agroscan_db
DB_USER=root
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=3306

# Service IA
IA_API_URL=http://localhost:8001/predict
IA_API_TIMEOUT=10

# Email (OTP reset mot de passe)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

---

## Authentification

Toutes les requêtes (sauf celles marquées `Public`) nécessitent le header :
```
Authorization: Bearer <access_token>
```

**Obtenir les tokens :**

```http
POST /api/auth/login/
Content-Type: application/json

{ "username": "...", "password": "..." }
```

Réponse :
```json
{ "access": "...", "refresh": "..." }
```

---

## Endpoints API

### Authentification

| Méthode | Endpoint | Accès | Description |
|---------|----------|-------|-------------|
| POST | `/api/auth/register/` | Public | Créer un compte (`username`, `email`, `password`, `phone_number`) |
| POST | `/api/auth/login/` | Public | Connexion → retourne `access` + `refresh` |
| POST | `/api/auth/refresh/` | Public | Rafraîchir l'access token |
| POST | `/api/auth/logout/` | Auth | Révoquer le refresh token |
| GET | `/api/auth/me/` | Auth | Infos utilisateur connecté |
| GET | `/api/auth/profile/` | Auth | Profil détaillé (id, username, email, phone_number) |
| POST | `/api/auth/request-reset/` | Public | Envoyer un OTP par email |
| POST | `/api/auth/verify-otp/` | Public | Vérifier l'OTP (`email`, `otp`) |
| POST | `/api/auth/reset-password/` | Public | Changer le mot de passe (`email`, `new_password`) |

### Plantes (catalogue)

| Méthode | Endpoint | Accès | Description |
|---------|----------|-------|-------------|
| GET/POST | `/api/plantes/categories/` | Auth | Lister / créer des catégories |
| GET/POST | `/api/plantes/plantes/` | Auth | Lister / créer des plantes |
| GET/PUT/DELETE | `/api/plantes/plantes/<id>/` | Auth | Détail / modifier / supprimer |

### Maladies (catalogue IA)

| Méthode | Endpoint | Accès | Description |
|---------|----------|-------|-------------|
| GET | `/api/diseases/` | Public | Liste des 38 maladies reconnues |
| POST | `/api/diseases/` | Auth | Créer une maladie |
| GET/PUT/DELETE | `/api/diseases/<id>/` | Public/Auth | Détail / modifier / supprimer |

### Traitements

| Méthode | Endpoint | Accès | Description |
|---------|----------|-------|-------------|
| GET | `/api/treatments/` | Public | Tous les traitements |
| GET | `/api/treatments/disease/<id>/` | Public | Traitements d'une maladie |

### Jardins & Plantes utilisateur

| Méthode | Endpoint | Accès | Description |
|---------|----------|-------|-------------|
| GET/POST | `/api/garden/gardens/` | Auth | Jardins de l'utilisateur |
| GET/PUT/DELETE | `/api/garden/gardens/<id>/` | Auth | Détail / modifier / supprimer un jardin |
| GET/POST | `/api/garden/userplants/` | Auth | Plantes de l'utilisateur |
| GET/PUT/DELETE | `/api/garden/userplants/<id>/` | Auth | Détail / modifier / supprimer une plante |
| POST | `/api/garden/userplants/<id>/toggle-favorite/` | Auth | Marquer / démarquer en favori |

### Prédiction IA (endpoint principal)

| Méthode | Endpoint | Accès | Description |
|---------|----------|-------|-------------|
| POST | `/api/predictions/predict/` | Auth | Analyser une image et créer un diagnostic complet |

**Requête :**
```http
POST /api/predictions/predict/
Content-Type: multipart/form-data
Authorization: Bearer <token>

image=<fichier>
action=diagnose
```

**Réponse (201) :**
```json
{
  "prediction_id": 123,
  "status": "infected",
  "confidence": 0.94,
  "image_url": "http://localhost:8000/media/predictions/...",
  "plant_name": "Tomato___Late_blight",
  "user_plant_id": 456,
  "disease_id": 12,
  "disease_name": "Late_blight",
  "common_disease_name": "Mildiou tardif",
  "description": "...",
  "symptoms": "...",
  "treatment": "..."
}
```

**Ce que fait cet endpoint en interne :**
1. Envoie l'image au service IA (`localhost:8001/predict`)
2. Récupère `predicted_label` (ex: `Tomato___Late_blight`) et `confidence`
3. Cherche la `Disease` correspondante en base
4. Crée une `UserPlant` (instance plante de l'utilisateur)
5. Crée une `PlantImage` (sauvegarde l'image)
6. Crée une `Prediction` (lien user_plant + disease + confidence)
7. Crée un `Diagnostic` (symptômes + traitement + sévérité)
8. Retourne toutes les données enrichies

### Diagnostics (historique)

| Méthode | Endpoint | Accès | Description |
|---------|----------|-------|-------------|
| GET/POST | `/api/diagnostics/diagnostics/` | Auth | Historique des diagnostics |
| GET/PUT/DELETE | `/api/diagnostics/diagnostics/<id>/` | Auth | Détail / modifier / supprimer |

### Images de plantes

| Méthode | Endpoint | Accès | Description |
|---------|----------|-------|-------------|
| GET/POST | `/api/plant-images/` | Auth | Galerie images des plantes |

### Météo

| Méthode | Endpoint | Accès | Description |
|---------|----------|-------|-------------|
| GET | `/api/weather/meteo/` | Auth | Données météo aléatoires (mock) |

---

## Modèles de données

### `User` (auth_app)
Étend `AbstractUser`. Champs supplémentaires : `role` (admin/user), `email` (unique), `phone_number`.

### `OTP` (auth_app)
Code 6 chiffres lié à un utilisateur, usage unique (`is_used`).

### `Categorie` (plantes)
Catégorie de plante. Champ unique : `nom`.

### `Plante` (plantes)
Définition générique d'une plante. Liée à une catégorie et à un utilisateur (propriétaire du catalogue).
Champs : `nom`, `categorie`, `image`, `utilisateur`, `chimical_name`, `description`.

### `Disease` (disease_app)
Maladie reconnue par l'IA. `name` = label exact du modèle (format `Plant___Disease`).
`symptoms` et `treatment` stockés en JSON string.
Relation ManyToMany avec `Plante`.

### `DiseaseImage` (disease_app)
Images supplémentaires pour une maladie.

### `Treatment` (treatment_app)
Traitement associé à une maladie.
Champs : `disease`, `title`, `description`, `product_name`, `application_instructions`.

### `Garden` (garden_app)
Jardin d'un utilisateur. Champs : `user`, `name`, `location`.

### `UserPlant` (garden_app) — modèle central
Instance concrète d'une plante pour un utilisateur.
Champs : `user`, `garden`, `plant` (FK Plante), `nickname`, `date_added`, `image`, `categorie`, `status` (sain/malade/inconnu), `is_favorite`.
Créé automatiquement lors d'une prédiction IA.

### `Prediction` (prediction_app)
Résultat d'une prédiction IA.
Champs : `user`, `user_plant`, `image`, `predicted_disease`, `status` (healthy/infected/unknown), `confidence`.

### `Identify` (prediction_app)
Enregistrement brut du résultat IA.
Champs : `user`, `plant_name`, `is_healthy`.

### `Diagnostic` (diagnostic_app)
Diagnostic médical d'une plante.
Champs : `user`, `user_plant`, `disease_name`, `symptom_description`, `severity` (faible/modéré/élevé), `recommendation`, `image`, `prediction_confidence`, `source` (manuel/ia).

### `PlantImage` (plantimage_app)
Photo d'une plante utilisateur.
Champs : `user`, `user_plant`, `image`, `note`, `taken_at`.

### `SyncedScanResult` (scan_app)
Résultat de scan synchronisé (pas d'endpoint actif).
Champs : `action`, `result`, `timestamp`, `image`.

---

## Maladies reconnues par l'IA (38 classes)

Le modèle IA reconnaît 38 classes au format `PlanteName___DiseaseName` :

| Plante | Maladies détectées |
|--------|--------------------|
| Apple | Apple_scab, Black_rot, Cedar_apple_rust, healthy |
| Blueberry | healthy |
| Cherry | Powdery_mildew, healthy |
| Corn (Maize) | Cercospora_leaf_spot, Common_rust, Northern_Leaf_Blight, healthy |
| Grape | Black_rot, Esca_(Black_Measles), Leaf_blight_(Isariopsis), healthy |
| Orange | Haunglongbing_(Citrus_greening) |
| Peach | Bacterial_spot, healthy |
| Pepper (Bell) | Bacterial_spot, healthy |
| Potato | Early_blight, Late_blight, healthy |
| Raspberry | healthy |
| Soybean | healthy |
| Squash | Powdery_mildew |
| Strawberry | Leaf_scorch, healthy |
| Tomato | Bacterial_spot, Early_blight, Late_blight, Leaf_Mold, Septoria_leaf_spot, Spider_mites, Target_Spot, Tomato_Yellow_Leaf_Curl_Virus, Tomato_mosaic_virus, healthy |

---

## Frontend (Landing Page)

**URL :** `http://localhost:3000` (dev)

### Pages et sections

La landing page (`frontend/app/page.tsx`) est composée des sections suivantes :

| Composant | Description |
|-----------|-------------|
| `Navbar` | Navigation avec scroll effect glass + menu mobile |
| `Hero` | Titre, CTA, visualisation animée du scan IA |
| `Features` | Grille bento des 8 fonctionnalités de l'API |
| `HowItWorks` | Étapes d'utilisation de l'API |
| `DiseaseShowcase` | Présentation du catalogue de maladies |
| `Stats` | Chiffres clés (compteurs animés) |
| `ApiShowcase` | Exemples de code / réponses API |
| `CTA` | Appel à l'action final |
| `Footer` | Pied de page |

### Palette couleurs

```css
Vert primaire  : #52B788
Vert secondaire: #8FD5A6
Fond sombre    : #040C06 / #07130A / #0C1C0E
Or accent      : #C9A227
Orange accent  : #F97316
Bleu accent    : #60A5FA
Bordures       : #1C3A22 / #2A4D30
```

### Bibliothèques utilisées

- `framer-motion` — animations de sections et composants
- `lucide-react` — icônes
- `shadcn/ui` — composants de base (Badge, Button, Card...)
- Magic UI — effets spéciaux (BorderBeam, BlurFade, NumberTicker, Particles, ShimmerButton)

---

## Workflow utilisateur complet

```
1. POST /api/auth/register/           → créer un compte
2. POST /api/auth/login/              → obtenir les tokens JWT
3. POST /api/predictions/predict/     → uploader une photo de plante
   └─ L'API appelle le service IA (port 8001)
   └─ Crée automatiquement : UserPlant + Prediction + Diagnostic
4. GET /api/diagnostics/diagnostics/  → voir l'historique des diagnostics
5. GET /api/garden/userplants/        → voir toutes ses plantes analysées
6. POST /garden/userplants/<id>/toggle-favorite/ → marquer en favori
7. GET /api/treatments/disease/<id>/  → consulter les traitements recommandés
8. GET /api/weather/meteo/            → données météo contextuelles
9. POST /api/auth/logout/             → déconnexion (révocation du token)
```

---

## Points d'attention

- **Durée du token d'accès** : 24h en dev — à réduire à 15 min en production.
- **Base de données** : MySQL utilisé — les règles de sécurité globales recommandent PostgreSQL pour la production.
- **Service IA** : doit tourner séparément sur le port 8001. L'API principal échoue si ce service est indisponible.
- **Secrets en dur** : le `JWT_SIGNING_KEY` est visible dans `settings.py` — le déplacer en variable d'environnement avant tout déploiement.
- **DEBUG=True** et `ALLOWED_HOSTS=['*']` — à restreindre absolument en production.
- **OTP reset password** : aucune session ou token de sécurité entre verify-otp et reset-password — à sécuriser.
- **Météo** : données 100% aléatoires, pas d'API météo réelle connectée.
