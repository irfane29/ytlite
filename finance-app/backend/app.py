"""Application Flask pour la gestion financière d'auto-entreprise"""
from flask import Flask, render_template, request, jsonify, redirect, url_for
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import os

from config import Config
from models import db, Client, Facture, LigneFacture, Depense, Parametre

app = Flask(__name__,
            template_folder='../frontend/templates',
            static_folder='../frontend/static')
app.config.from_object(Config)

# Initialisation de la base de données
db.init_app(app)


@app.before_request
def create_tables():
    """Crée les tables de la base de données si elles n'existent pas"""
    db.create_all()


# ============================================================================
# ROUTES PRINCIPALES
# ============================================================================

@app.route('/')
def index():
    """Page d'accueil avec tableau de bord"""
    return render_template('index.html')


@app.route('/dashboard')
def dashboard():
    """Page du tableau de bord avec les statistiques"""
    return render_template('dashboard.html')


# ============================================================================
# API - TABLEAU DE BORD
# ============================================================================

@app.route('/api/dashboard/stats')
def get_dashboard_stats():
    """Récupère les statistiques pour le tableau de bord"""
    try:
        # Période actuelle (mois en cours)
        today = datetime.now()
        debut_mois = today.replace(day=1)
        debut_annee = today.replace(month=1, day=1)

        # Chiffre d'affaires du mois
        factures_mois = Facture.query.filter(
            Facture.date_emission >= debut_mois,
            Facture.statut == 'payee'
        ).all()
        ca_mois = sum(f.montant_ttc for f in factures_mois)

        # Chiffre d'affaires de l'année
        factures_annee = Facture.query.filter(
            Facture.date_emission >= debut_annee,
            Facture.statut == 'payee'
        ).all()
        ca_annee = sum(f.montant_ttc for f in factures_annee)

        # Dépenses du mois
        depenses_mois = Depense.query.filter(
            Depense.date >= debut_mois
        ).all()
        total_depenses_mois = sum(d.montant for d in depenses_mois)

        # Dépenses de l'année
        depenses_annee = Depense.query.filter(
            Depense.date >= debut_annee
        ).all()
        total_depenses_annee = sum(d.montant for d in depenses_annee)

        # Calcul des cotisations sociales
        params = Parametre.query.first()
        taux_cotisation = 0.217  # Par défaut, prestations de services
        if params and params.type_activite:
            taux_cotisation = Config.TAUX_COTISATIONS.get(
                params.type_activite, 0.217
            )

        cotisations_mois = ca_mois * taux_cotisation
        cotisations_annee = ca_annee * taux_cotisation

        # Bénéfice
        benefice_mois = ca_mois - total_depenses_mois - cotisations_mois
        benefice_annee = ca_annee - total_depenses_annee - cotisations_annee

        # Factures en attente
        factures_attente = Facture.query.filter_by(statut='en_attente').count()

        # Factures en retard
        factures_retard = Facture.query.filter(
            Facture.statut == 'en_attente',
            Facture.date_echeance < today.date()
        ).count()

        return jsonify({
            'success': True,
            'data': {
                'ca_mois': round(ca_mois, 2),
                'ca_annee': round(ca_annee, 2),
                'depenses_mois': round(total_depenses_mois, 2),
                'depenses_annee': round(total_depenses_annee, 2),
                'cotisations_mois': round(cotisations_mois, 2),
                'cotisations_annee': round(cotisations_annee, 2),
                'benefice_mois': round(benefice_mois, 2),
                'benefice_annee': round(benefice_annee, 2),
                'factures_attente': factures_attente,
                'factures_retard': factures_retard,
                'taux_cotisation': taux_cotisation * 100
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/dashboard/chart-data')
def get_chart_data():
    """Récupère les données pour les graphiques"""
    try:
        today = datetime.now()
        months_data = []

        # Données des 6 derniers mois
        for i in range(5, -1, -1):
            month_date = today - relativedelta(months=i)
            debut_mois = month_date.replace(day=1)
            if i > 0:
                fin_mois = (today - relativedelta(months=i-1)).replace(day=1)
            else:
                fin_mois = today

            # CA du mois
            factures = Facture.query.filter(
                Facture.date_emission >= debut_mois,
                Facture.date_emission < fin_mois,
                Facture.statut == 'payee'
            ).all()
            ca = sum(f.montant_ttc for f in factures)

            # Dépenses du mois
            depenses = Depense.query.filter(
                Depense.date >= debut_mois,
                Depense.date < fin_mois
            ).all()
            total_depenses = sum(d.montant for d in depenses)

            months_data.append({
                'mois': month_date.strftime('%b %Y'),
                'ca': round(ca, 2),
                'depenses': round(total_depenses, 2)
            })

        return jsonify({
            'success': True,
            'data': months_data
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# ============================================================================
# API - CLIENTS
# ============================================================================

@app.route('/api/clients', methods=['GET', 'POST'])
def clients():
    """Liste tous les clients ou crée un nouveau client"""
    if request.method == 'GET':
        clients = Client.query.order_by(Client.nom).all()
        return jsonify({
            'success': True,
            'data': [c.to_dict() for c in clients]
        })

    if request.method == 'POST':
        try:
            data = request.get_json()
            client = Client(
                nom=data['nom'],
                email=data.get('email'),
                telephone=data.get('telephone'),
                adresse=data.get('adresse'),
                code_postal=data.get('code_postal'),
                ville=data.get('ville'),
                siret=data.get('siret')
            )
            db.session.add(client)
            db.session.commit()
            return jsonify({
                'success': True,
                'data': client.to_dict()
            }), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/clients/<int:client_id>', methods=['GET', 'PUT', 'DELETE'])
def client_detail(client_id):
    """Récupère, modifie ou supprime un client"""
    client = Client.query.get_or_404(client_id)

    if request.method == 'GET':
        return jsonify({
            'success': True,
            'data': client.to_dict()
        })

    if request.method == 'PUT':
        try:
            data = request.get_json()
            client.nom = data.get('nom', client.nom)
            client.email = data.get('email', client.email)
            client.telephone = data.get('telephone', client.telephone)
            client.adresse = data.get('adresse', client.adresse)
            client.code_postal = data.get('code_postal', client.code_postal)
            client.ville = data.get('ville', client.ville)
            client.siret = data.get('siret', client.siret)
            db.session.commit()
            return jsonify({
                'success': True,
                'data': client.to_dict()
            })
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400

    if request.method == 'DELETE':
        try:
            db.session.delete(client)
            db.session.commit()
            return jsonify({'success': True})
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400


# ============================================================================
# API - FACTURES
# ============================================================================

@app.route('/api/factures', methods=['GET', 'POST'])
def factures():
    """Liste toutes les factures ou crée une nouvelle facture"""
    if request.method == 'GET':
        factures = Facture.query.order_by(Facture.date_emission.desc()).all()
        return jsonify({
            'success': True,
            'data': [f.to_dict() for f in factures]
        })

    if request.method == 'POST':
        try:
            data = request.get_json()

            # Génération du numéro de facture
            annee = datetime.now().year
            derniere_facture = Facture.query.filter(
                Facture.numero.like(f'F{annee}%')
            ).order_by(Facture.numero.desc()).first()

            if derniere_facture:
                dernier_num = int(derniere_facture.numero.split('-')[1])
                nouveau_num = dernier_num + 1
            else:
                nouveau_num = 1

            numero = f'F{annee}-{nouveau_num:04d}'

            # Création de la facture
            facture = Facture(
                numero=numero,
                client_id=data['client_id'],
                date_emission=datetime.strptime(data['date_emission'], '%Y-%m-%d').date(),
                date_echeance=datetime.strptime(data['date_echeance'], '%Y-%m-%d').date() if data.get('date_echeance') else None,
                description=data.get('description'),
                taux_tva=float(data.get('taux_tva', 0)),
                montant_ht=0,
                montant_ttc=0,
                statut=data.get('statut', 'en_attente'),
                notes=data.get('notes')
            )
            db.session.add(facture)
            db.session.flush()  # Pour obtenir l'ID de la facture

            # Ajout des lignes
            for ligne_data in data.get('lignes', []):
                ligne = LigneFacture(
                    facture_id=facture.id,
                    description=ligne_data['description'],
                    quantite=float(ligne_data['quantite']),
                    prix_unitaire=float(ligne_data['prix_unitaire']),
                    montant_total=0
                )
                ligne.calculer_total()
                db.session.add(ligne)

            # Calcul des montants totaux
            db.session.flush()
            facture.calculer_montants()

            db.session.commit()
            return jsonify({
                'success': True,
                'data': facture.to_dict()
            }), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/factures/<int:facture_id>', methods=['GET', 'PUT', 'DELETE'])
def facture_detail(facture_id):
    """Récupère, modifie ou supprime une facture"""
    facture = Facture.query.get_or_404(facture_id)

    if request.method == 'GET':
        return jsonify({
            'success': True,
            'data': facture.to_dict()
        })

    if request.method == 'PUT':
        try:
            data = request.get_json()
            facture.client_id = data.get('client_id', facture.client_id)
            facture.date_emission = datetime.strptime(data['date_emission'], '%Y-%m-%d').date() if data.get('date_emission') else facture.date_emission
            facture.date_echeance = datetime.strptime(data['date_echeance'], '%Y-%m-%d').date() if data.get('date_echeance') else facture.date_echeance
            facture.description = data.get('description', facture.description)
            facture.taux_tva = float(data.get('taux_tva', facture.taux_tva))
            facture.statut = data.get('statut', facture.statut)
            facture.notes = data.get('notes', facture.notes)

            if data.get('statut') == 'payee' and not facture.date_paiement:
                facture.date_paiement = datetime.now().date()

            # Mise à jour des lignes si fournies
            if 'lignes' in data:
                # Supprimer les anciennes lignes
                LigneFacture.query.filter_by(facture_id=facture.id).delete()

                # Ajouter les nouvelles lignes
                for ligne_data in data['lignes']:
                    ligne = LigneFacture(
                        facture_id=facture.id,
                        description=ligne_data['description'],
                        quantite=float(ligne_data['quantite']),
                        prix_unitaire=float(ligne_data['prix_unitaire']),
                        montant_total=0
                    )
                    ligne.calculer_total()
                    db.session.add(ligne)

                db.session.flush()
                facture.calculer_montants()

            db.session.commit()
            return jsonify({
                'success': True,
                'data': facture.to_dict()
            })
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400

    if request.method == 'DELETE':
        try:
            db.session.delete(facture)
            db.session.commit()
            return jsonify({'success': True})
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400


# ============================================================================
# API - DÉPENSES
# ============================================================================

@app.route('/api/depenses', methods=['GET', 'POST'])
def depenses():
    """Liste toutes les dépenses ou crée une nouvelle dépense"""
    if request.method == 'GET':
        depenses = Depense.query.order_by(Depense.date.desc()).all()
        return jsonify({
            'success': True,
            'data': [d.to_dict() for d in depenses]
        })

    if request.method == 'POST':
        try:
            data = request.get_json()
            depense = Depense(
                date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
                categorie=data['categorie'],
                description=data['description'],
                montant=float(data['montant']),
                tva_recuperable=float(data.get('tva_recuperable', 0)),
                fournisseur=data.get('fournisseur'),
                numero_facture=data.get('numero_facture'),
                notes=data.get('notes')
            )
            db.session.add(depense)
            db.session.commit()
            return jsonify({
                'success': True,
                'data': depense.to_dict()
            }), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/depenses/<int:depense_id>', methods=['GET', 'PUT', 'DELETE'])
def depense_detail(depense_id):
    """Récupère, modifie ou supprime une dépense"""
    depense = Depense.query.get_or_404(depense_id)

    if request.method == 'GET':
        return jsonify({
            'success': True,
            'data': depense.to_dict()
        })

    if request.method == 'PUT':
        try:
            data = request.get_json()
            depense.date = datetime.strptime(data['date'], '%Y-%m-%d').date() if data.get('date') else depense.date
            depense.categorie = data.get('categorie', depense.categorie)
            depense.description = data.get('description', depense.description)
            depense.montant = float(data.get('montant', depense.montant))
            depense.tva_recuperable = float(data.get('tva_recuperable', depense.tva_recuperable))
            depense.fournisseur = data.get('fournisseur', depense.fournisseur)
            depense.numero_facture = data.get('numero_facture', depense.numero_facture)
            depense.notes = data.get('notes', depense.notes)
            db.session.commit()
            return jsonify({
                'success': True,
                'data': depense.to_dict()
            })
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400

    if request.method == 'DELETE':
        try:
            db.session.delete(depense)
            db.session.commit()
            return jsonify({'success': True})
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400


# ============================================================================
# API - PARAMÈTRES
# ============================================================================

@app.route('/api/parametres', methods=['GET', 'POST', 'PUT'])
def parametres():
    """Récupère ou met à jour les paramètres de l'entreprise"""
    if request.method == 'GET':
        params = Parametre.query.first()
        if params:
            return jsonify({
                'success': True,
                'data': params.to_dict()
            })
        else:
            return jsonify({
                'success': True,
                'data': None
            })

    if request.method in ['POST', 'PUT']:
        try:
            data = request.get_json()
            params = Parametre.query.first()

            if not params:
                params = Parametre()
                db.session.add(params)

            params.nom_entreprise = data.get('nom_entreprise', params.nom_entreprise if params else None)
            params.siret = data.get('siret', params.siret if params else None)
            params.adresse = data.get('adresse', params.adresse if params else None)
            params.code_postal = data.get('code_postal', params.code_postal if params else None)
            params.ville = data.get('ville', params.ville if params else None)
            params.email = data.get('email', params.email if params else None)
            params.telephone = data.get('telephone', params.telephone if params else None)
            params.type_activite = data.get('type_activite', params.type_activite if params else None)
            params.regime_tva = data.get('regime_tva', params.regime_tva if params else 'franchise')

            db.session.commit()
            return jsonify({
                'success': True,
                'data': params.to_dict()
            })
        except Exception as e:
            db.session.rollback()
            return jsonify({'success': False, 'error': str(e)}), 400


# ============================================================================
# GESTION DES ERREURS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    """Gestion des erreurs 404"""
    return jsonify({'success': False, 'error': 'Resource not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Gestion des erreurs 500"""
    db.session.rollback()
    return jsonify({'success': False, 'error': 'Internal server error'}), 500


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
