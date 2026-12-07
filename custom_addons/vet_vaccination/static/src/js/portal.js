/** @odoo-module **/

document.addEventListener('DOMContentLoaded', function() {
    console.log("Portail de vaccination chargé !");
    
    // Exemple : Bouton pour déclencher le workflow n8n
    const btnRappel = document.getElementById('btn-rappel');
    if (btnRappel) {
        btnRappel.addEventListener('click', async function() {
            try {
                // Lina mettra ici l'URL de son webhook n8n
                const webhookUrl = 'http://n8n:5678/webhook/vaccine-reminder';
                
                const response = await fetch(webhookUrl, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ action: 'send_reminders' })
                });
                
                alert("Rappels envoyés via n8n !");
            } catch (error) {
                console.error("Erreur n8n:", error);
            }
        });
    }
});