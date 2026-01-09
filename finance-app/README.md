# Application de Gestion Financière pour Auto-Entreprise

Application web complète pour gérer les finances de votre auto-entreprise en France.

## Fonctionnalités

### 📊 Tableau de bord
- Vue d'ensemble des finances (CA, dépenses, bénéfices)
- Statistiques mensuelles et annuelles
- Graphiques d'évolution
- Calcul automatique des cotisations sociales URSSAF

### 📄 Gestion des factures
- Création et édition de factures
- Génération automatique des numéros de facture (F2024-0001, etc.)
- Suivi des statuts (en attente, payée, annulée)
- Gestion des échéances et alertes de retard
- Calcul automatique HT/TTC avec TVA

### 💰 Gestion des dépenses
- Enregistrement des dépenses professionnelles
- Catégorisation (matériel, déplacement, formation, etc.)
- Suivi de la TVA récupérable
- Gestion des fournisseurs et numéros de facture

### 👥 Gestion des clients
- Carnet d'adresses complet
- Informations détaillées (SIRET, coordonnées)
- Historique des factures par client

### ⚙️ Paramètres
- Configuration de votre entreprise
- Type d'activité (vente, prestations de services, libéral)
- Régime de TVA (franchise, réel simplifié, réel normal)
- Calcul automatique des taux de cotisations

## Installation

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Installation des dépendances

```bash
cd finance-app
pip install -r requirements.txt
```

### Configuration

L'application utilise SQLite par défaut, aucune configuration de base de données n'est nécessaire.

Pour personnaliser la configuration, modifiez le fichier `backend/config.py`.

## Lancement de l'application

```bash
cd backend
python app.py
```

L'application sera accessible à l'adresse : `http://localhost:5000`

## Structure du projet

```
finance-app/
├── backend/
│   ├── app.py              # Application Flask principale
│   ├── models.py           # Modèles de base de données
│   └── config.py           # Configuration
├── frontend/
│   ├── templates/          # Templates HTML
│   │   ├── base.html
│   │   └── index.html
│   └── static/             # Fichiers statiques
│       ├── css/
│       │   └── style.css
│       └── js/
│           ├── app.js
│           └── dashboard.js
├── database/               # Base de données SQLite (générée automatiquement)
└── requirements.txt        # Dépendances Python
```

## API REST

L'application expose une API REST complète :

### Clients
- `GET /api/clients` - Liste tous les clients
- `POST /api/clients` - Crée un nouveau client
- `GET /api/clients/<id>` - Récupère un client
- `PUT /api/clients/<id>` - Met à jour un client
- `DELETE /api/clients/<id>` - Supprime un client

### Factures
- `GET /api/factures` - Liste toutes les factures
- `POST /api/factures` - Crée une nouvelle facture
- `GET /api/factures/<id>` - Récupère une facture
- `PUT /api/factures/<id>` - Met à jour une facture
- `DELETE /api/factures/<id>` - Supprime une facture

### Dépenses
- `GET /api/depenses` - Liste toutes les dépenses
- `POST /api/depenses` - Crée une nouvelle dépense
- `GET /api/depenses/<id>` - Récupère une dépense
- `PUT /api/depenses/<id>` - Met à jour une dépense
- `DELETE /api/depenses/<id>` - Supprime une dépense

### Paramètres
- `GET /api/parametres` - Récupère les paramètres
- `POST /api/parametres` - Crée/met à jour les paramètres

### Statistiques
- `GET /api/dashboard/stats` - Statistiques du tableau de bord
- `GET /api/dashboard/chart-data` - Données pour les graphiques

## Taux de cotisations sociales (2024)

- **Vente de marchandises** : 12.5%
- **Prestations de services commerciales** : 21.7%
- **Activités libérales** : 21.8%

Ces taux sont configurables dans `backend/config.py`.

## Seuils de CA (2024)

- **Vente de marchandises** : 188 700 €
- **Prestations de services** : 77 700 €

## Technologies utilisées

- **Backend** : Flask (Python)
- **Base de données** : SQLite avec SQLAlchemy ORM
- **Frontend** : HTML5, CSS3, JavaScript (Vanilla)
- **UI Framework** : Bootstrap 5
- **Graphiques** : Chart.js
- **Génération PDF** : ReportLab

## Évolutions futures

- [ ] Génération de factures PDF
- [ ] Export des données (CSV, Excel)
- [ ] Déclaration URSSAF automatique
- [ ] Gestion multi-utilisateurs
- [ ] Application mobile
- [ ] Synchronisation cloud
- [ ] Connexion bancaire pour import automatique

## Sécurité

⚠️ **Important** : Cette application est prévue pour un usage local ou en environnement sécurisé.

Pour une utilisation en production :
- Changez la `SECRET_KEY` dans `config.py`
- Ajoutez une authentification utilisateur
- Utilisez HTTPS
- Configurez un serveur de production (Gunicorn, nginx)
- Migrez vers PostgreSQL pour de meilleures performances

## Licence

Ce projet est fourni à titre personnel et éducatif.

## Support

Pour toute question ou suggestion, n'hésitez pas à créer une issue sur le dépôt.

---

**Bon développement ! 💼💰**
