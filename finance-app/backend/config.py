"""Configuration de l'application"""
import os

class Config:
    """Configuration de base"""
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, '..', 'database', 'finance.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Configuration pour l'auto-entreprise
    # Taux de cotisations sociales (2024)
    TAUX_COTISATIONS = {
        'vente_marchandises': 0.125,  # 12.5% pour achat/revente
        'prestations_services_commerciales': 0.217,  # 21.7% pour prestations de services commerciales
        'prestations_services_liberales': 0.218,  # 21.8% pour activités libérales
    }

    # Seuils de CA (2024)
    SEUILS_CA = {
        'vente_marchandises': 188700,
        'prestations_services': 77700,
    }
