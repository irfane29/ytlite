#!/bin/bash

# Script de démarrage de l'application de gestion financière

cd "$(dirname "$0")/backend"

echo "🚀 Démarrage de l'application de gestion financière..."
echo ""
echo "📍 L'application sera accessible sur:"
echo "   http://localhost:5000"
echo ""
echo "⏹️  Pour arrêter l'application, appuyez sur Ctrl+C"
echo ""

python3 app.py
