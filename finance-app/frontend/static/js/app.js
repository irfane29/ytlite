/**
 * Application de gestion financière
 * Fonctions utilitaires globales
 */

// Configuration de l'API
const API_BASE_URL = '';

/**
 * Effectue une requête API
 */
async function apiRequest(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Une erreur est survenue');
        }

        return data;
    } catch (error) {
        console.error('Erreur API:', error);
        throw error;
    }
}

/**
 * Affiche une alerte
 */
function showAlert(message, type = 'info') {
    const alertContainer = document.getElementById('alerts-container');
    const alertId = `alert-${Date.now()}`;

    const alertHtml = `
        <div id="${alertId}" class="alert alert-${type} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;

    alertContainer.insertAdjacentHTML('beforeend', alertHtml);

    // Auto-dismiss après 5 secondes
    setTimeout(() => {
        const alertElement = document.getElementById(alertId);
        if (alertElement) {
            const bsAlert = new bootstrap.Alert(alertElement);
            bsAlert.close();
        }
    }, 5000);
}

/**
 * Formate un montant en euros
 */
function formatMontant(montant) {
    return new Intl.NumberFormat('fr-FR', {
        style: 'currency',
        currency: 'EUR'
    }).format(montant);
}

/**
 * Formate une date
 */
function formatDate(dateString) {
    if (!dateString) return '';
    const date = new Date(dateString);
    return new Intl.DateTimeFormat('fr-FR').format(date);
}

/**
 * Obtient la date du jour au format YYYY-MM-DD
 */
function getTodayDate() {
    return new Date().toISOString().split('T')[0];
}

/**
 * Met à jour la navigation active
 */
function updateActiveNav(navId) {
    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
    });
    const activeLink = document.getElementById(navId);
    if (activeLink) {
        activeLink.classList.add('active');
    }
}

/**
 * Affiche un spinner de chargement
 */
function showLoading(containerId) {
    const container = document.getElementById(containerId);
    if (container) {
        container.innerHTML = `
            <div class="spinner-container">
                <div class="spinner-border text-primary" role="status">
                    <span class="visually-hidden">Chargement...</span>
                </div>
            </div>
        `;
    }
}

/**
 * Affiche un état vide
 */
function showEmptyState(containerId, icon, message) {
    const container = document.getElementById(containerId);
    if (container) {
        container.innerHTML = `
            <div class="empty-state">
                <i class="bi bi-${icon}"></i>
                <p>${message}</p>
            </div>
        `;
    }
}

/**
 * Validation d'email
 */
function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

/**
 * Validation de SIRET
 */
function isValidSiret(siret) {
    const re = /^\d{14}$/;
    return re.test(siret);
}

/**
 * Obtient le badge de statut pour une facture
 */
function getStatutBadge(statut) {
    const badges = {
        'en_attente': '<span class="badge statut-en-attente">En attente</span>',
        'payee': '<span class="badge statut-payee">Payée</span>',
        'annulee': '<span class="badge statut-annulee">Annulée</span>'
    };
    return badges[statut] || statut;
}

/**
 * Ferme toutes les modales
 */
function closeAllModals() {
    const modals = document.querySelectorAll('.modal');
    modals.forEach(modal => {
        const bsModal = bootstrap.Modal.getInstance(modal);
        if (bsModal) {
            bsModal.hide();
        }
    });
}

/**
 * Confirmation de suppression
 */
function confirmDelete(message = 'Êtes-vous sûr de vouloir supprimer cet élément ?') {
    return confirm(message);
}

// Initialisation au chargement de la page
document.addEventListener('DOMContentLoaded', function() {
    // Met à jour la navigation active en fonction de l'URL
    const path = window.location.pathname;
    if (path === '/' || path === '/dashboard') {
        updateActiveNav('nav-dashboard');
    }
});

// Gestion des liens de navigation (pour SPA)
document.addEventListener('click', function(e) {
    const navLink = e.target.closest('.nav-link');
    if (navLink && navLink.id) {
        updateActiveNav(navLink.id);
    }
});

// Export des fonctions pour utilisation globale
window.API = {
    request: apiRequest
};

window.Utils = {
    showAlert,
    formatMontant,
    formatDate,
    getTodayDate,
    updateActiveNav,
    showLoading,
    showEmptyState,
    isValidEmail,
    isValidSiret,
    getStatutBadge,
    closeAllModals,
    confirmDelete
};
