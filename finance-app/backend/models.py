"""Modèles de base de données pour l'application de gestion financière"""
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Client(db.Model):
    """Modèle pour les clients"""
    __tablename__ = 'clients'

    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120))
    telephone = db.Column(db.String(20))
    adresse = db.Column(db.Text)
    code_postal = db.Column(db.String(10))
    ville = db.Column(db.String(100))
    siret = db.Column(db.String(14))
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)

    # Relations
    factures = db.relationship('Facture', backref='client', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Client {self.nom}>'

    def to_dict(self):
        """Convertit le client en dictionnaire"""
        return {
            'id': self.id,
            'nom': self.nom,
            'email': self.email,
            'telephone': self.telephone,
            'adresse': self.adresse,
            'code_postal': self.code_postal,
            'ville': self.ville,
            'siret': self.siret,
            'date_creation': self.date_creation.isoformat() if self.date_creation else None
        }


class Facture(db.Model):
    """Modèle pour les factures"""
    __tablename__ = 'factures'

    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(50), unique=True, nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=False)
    date_emission = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    date_echeance = db.Column(db.Date)
    description = db.Column(db.Text)
    montant_ht = db.Column(db.Float, nullable=False)
    taux_tva = db.Column(db.Float, default=0.0)  # 0%, 5.5%, 10%, 20%
    montant_ttc = db.Column(db.Float, nullable=False)
    statut = db.Column(db.String(20), default='en_attente')  # en_attente, payee, annulee
    date_paiement = db.Column(db.Date)
    notes = db.Column(db.Text)
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)

    # Relations
    lignes = db.relationship('LigneFacture', backref='facture', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Facture {self.numero}>'

    def calculer_montants(self):
        """Calcule les montants HT et TTC à partir des lignes"""
        self.montant_ht = sum(ligne.montant_total for ligne in self.lignes)
        montant_tva = self.montant_ht * (self.taux_tva / 100)
        self.montant_ttc = self.montant_ht + montant_tva

    def to_dict(self):
        """Convertit la facture en dictionnaire"""
        return {
            'id': self.id,
            'numero': self.numero,
            'client_id': self.client_id,
            'client_nom': self.client.nom if self.client else None,
            'date_emission': self.date_emission.isoformat() if self.date_emission else None,
            'date_echeance': self.date_echeance.isoformat() if self.date_echeance else None,
            'description': self.description,
            'montant_ht': self.montant_ht,
            'taux_tva': self.taux_tva,
            'montant_ttc': self.montant_ttc,
            'statut': self.statut,
            'date_paiement': self.date_paiement.isoformat() if self.date_paiement else None,
            'notes': self.notes,
            'lignes': [ligne.to_dict() for ligne in self.lignes]
        }


class LigneFacture(db.Model):
    """Modèle pour les lignes de facture"""
    __tablename__ = 'lignes_facture'

    id = db.Column(db.Integer, primary_key=True)
    facture_id = db.Column(db.Integer, db.ForeignKey('factures.id'), nullable=False)
    description = db.Column(db.String(200), nullable=False)
    quantite = db.Column(db.Float, default=1.0)
    prix_unitaire = db.Column(db.Float, nullable=False)
    montant_total = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f'<LigneFacture {self.description}>'

    def calculer_total(self):
        """Calcule le montant total de la ligne"""
        self.montant_total = self.quantite * self.prix_unitaire

    def to_dict(self):
        """Convertit la ligne en dictionnaire"""
        return {
            'id': self.id,
            'description': self.description,
            'quantite': self.quantite,
            'prix_unitaire': self.prix_unitaire,
            'montant_total': self.montant_total
        }


class Depense(db.Model):
    """Modèle pour les dépenses professionnelles"""
    __tablename__ = 'depenses'

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    categorie = db.Column(db.String(50), nullable=False)  # materiel, deplacement, formation, etc.
    description = db.Column(db.String(200), nullable=False)
    montant = db.Column(db.Float, nullable=False)
    tva_recuperable = db.Column(db.Float, default=0.0)
    fournisseur = db.Column(db.String(100))
    numero_facture = db.Column(db.String(50))
    notes = db.Column(db.Text)
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Depense {self.description}>'

    def to_dict(self):
        """Convertit la dépense en dictionnaire"""
        return {
            'id': self.id,
            'date': self.date.isoformat() if self.date else None,
            'categorie': self.categorie,
            'description': self.description,
            'montant': self.montant,
            'tva_recuperable': self.tva_recuperable,
            'fournisseur': self.fournisseur,
            'numero_facture': self.numero_facture,
            'notes': self.notes
        }


class Parametre(db.Model):
    """Modèle pour les paramètres de l'auto-entreprise"""
    __tablename__ = 'parametres'

    id = db.Column(db.Integer, primary_key=True)
    nom_entreprise = db.Column(db.String(100))
    siret = db.Column(db.String(14))
    adresse = db.Column(db.Text)
    code_postal = db.Column(db.String(10))
    ville = db.Column(db.String(100))
    email = db.Column(db.String(120))
    telephone = db.Column(db.String(20))
    type_activite = db.Column(db.String(50))  # vente_marchandises, prestations_services_commerciales, etc.
    regime_tva = db.Column(db.String(20), default='franchise')  # franchise, reel_simplifie, reel_normal
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Parametre {self.nom_entreprise}>'

    def to_dict(self):
        """Convertit les paramètres en dictionnaire"""
        return {
            'id': self.id,
            'nom_entreprise': self.nom_entreprise,
            'siret': self.siret,
            'adresse': self.adresse,
            'code_postal': self.code_postal,
            'ville': self.ville,
            'email': self.email,
            'telephone': self.telephone,
            'type_activite': self.type_activite,
            'regime_tva': self.regime_tva
        }
