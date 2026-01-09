/**
 * Dashboard - Gestion du tableau de bord
 */

let caChart = null;

// Charge les statistiques au chargement de la page
document.addEventListener('DOMContentLoaded', function() {
    loadDashboardStats();
    loadChartData();
});

/**
 * Charge les statistiques du tableau de bord
 */
async function loadDashboardStats() {
    try {
        const response = await API.request('/api/dashboard/stats');

        if (response.success) {
            const stats = response.data;

            // Mise à jour des cartes
            document.getElementById('ca-mois').textContent = Utils.formatMontant(stats.ca_mois);
            document.getElementById('ca-annee').textContent = Utils.formatMontant(stats.ca_annee);
            document.getElementById('depenses-mois').textContent = Utils.formatMontant(stats.depenses_mois);
            document.getElementById('benefice-mois').textContent = Utils.formatMontant(stats.benefice_mois);
            document.getElementById('cotisations-annee').textContent = Utils.formatMontant(stats.cotisations_annee);
            document.getElementById('taux-cotisation').textContent = stats.taux_cotisation.toFixed(1);
            document.getElementById('factures-attente').textContent = stats.factures_attente;
            document.getElementById('factures-retard').textContent = stats.factures_retard;

            // Coloration du bénéfice
            const beneficeElement = document.getElementById('benefice-mois');
            if (stats.benefice_mois < 0) {
                beneficeElement.classList.add('text-danger');
            } else {
                beneficeElement.classList.add('text-success');
            }
        }
    } catch (error) {
        Utils.showAlert('Erreur lors du chargement des statistiques: ' + error.message, 'danger');
    }
}

/**
 * Charge les données pour le graphique
 */
async function loadChartData() {
    try {
        const response = await API.request('/api/dashboard/chart-data');

        if (response.success) {
            const data = response.data;

            // Préparation des données pour Chart.js
            const labels = data.map(item => item.mois);
            const caData = data.map(item => item.ca);
            const depensesData = data.map(item => item.depenses);

            // Création du graphique
            const ctx = document.getElementById('caChart');
            if (caChart) {
                caChart.destroy();
            }

            caChart = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: labels,
                    datasets: [
                        {
                            label: 'Chiffre d\'affaires',
                            data: caData,
                            borderColor: 'rgb(13, 110, 253)',
                            backgroundColor: 'rgba(13, 110, 253, 0.1)',
                            tension: 0.4,
                            fill: true
                        },
                        {
                            label: 'Dépenses',
                            data: depensesData,
                            borderColor: 'rgb(255, 193, 7)',
                            backgroundColor: 'rgba(255, 193, 7, 0.1)',
                            tension: 0.4,
                            fill: true
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: true,
                    plugins: {
                        legend: {
                            position: 'top',
                        },
                        tooltip: {
                            callbacks: {
                                label: function(context) {
                                    let label = context.dataset.label || '';
                                    if (label) {
                                        label += ': ';
                                    }
                                    label += Utils.formatMontant(context.parsed.y);
                                    return label;
                                }
                            }
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: true,
                            ticks: {
                                callback: function(value) {
                                    return Utils.formatMontant(value);
                                }
                            }
                        }
                    }
                }
            });
        }
    } catch (error) {
        Utils.showAlert('Erreur lors du chargement du graphique: ' + error.message, 'danger');
    }
}

/**
 * Affiche le modal de nouvelle facture
 */
function showNewFactureModal() {
    Utils.showAlert('Fonctionnalité "Nouvelle facture" à implémenter', 'info');
    // TODO: Implémenter le modal de création de facture
}

/**
 * Affiche le modal de nouvelle dépense
 */
function showNewDepenseModal() {
    Utils.showAlert('Fonctionnalité "Nouvelle dépense" à implémenter', 'info');
    // TODO: Implémenter le modal de création de dépense
}

/**
 * Affiche le modal de nouveau client
 */
function showNewClientModal() {
    Utils.showAlert('Fonctionnalité "Nouveau client" à implémenter', 'info');
    // TODO: Implémenter le modal de création de client
}

// Rafraîchit les statistiques toutes les 5 minutes
setInterval(loadDashboardStats, 5 * 60 * 1000);
