# Installation de l'application sur votre ordinateur

## Étape 1: Télécharger le projet

Téléchargez tout le dossier `finance-app` sur votre ordinateur local.

## Étape 2: Installer Python

Assurez-vous d'avoir Python 3.8+ installé:
- **Windows**: Téléchargez depuis https://www.python.org/downloads/
- **Mac**: Python est déjà installé, ou utilisez `brew install python3`
- **Linux**: `sudo apt install python3 python3-pip`

## Étape 3: Installer les dépendances

Ouvrez un terminal/invite de commandes dans le dossier `finance-app` et exécutez:

```bash
pip install -r requirements.txt
```

Ou sur certains systèmes:
```bash
pip3 install -r requirements.txt
```

## Étape 4: Lancer l'application

### Sur Windows:
```bash
cd backend
python app.py
```

### Sur Mac/Linux:
```bash
./start.sh
```

Ou:
```bash
cd backend
python3 app.py
```

## Étape 5: Accéder à l'application

Ouvrez votre navigateur et allez sur:
**http://localhost:5000**

## ✅ C'est tout!

L'application devrait maintenant fonctionner sur votre ordinateur local.

## ⚠️ Résolution de problèmes

### Erreur "Module not found"
```bash
pip install Flask Flask-SQLAlchemy reportlab python-dateutil
```

### Port 5000 déjà utilisé
Modifiez la dernière ligne de `backend/app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Utilisez le port 8080 à la place
```

Puis accédez à http://localhost:8080
