# Projet ERP & Automatisation IA (Odoo 19 + n8n)

**ISG Sousse - Gestion des Technologies de l'Information (M. Wahbi Saied)**

## Sujet

Plateforme de E-Services & Prise de Rendez-vous pour une **clinique vétérinaire** :
dossiers animaux, rendez-vous, assistant IA de réservation et rappels automatiques (n8n).

## Équipe

| Membre      | Rôle                                                              |
| ----------- | ----------------------------------------------------------------- |
| Hajer       | Cheffe d'équipe, workflows n8n, rapport et soutenance             |
| Slim Dawahi | Développeur du module Odoo `vet_clinic` + API pour n8n            |
| Iteb        | Configuration des modules natifs Odoo, diagrammes Use Case / BPMN |
| Lina        | Tests et intégration frontend                                     |
| Ahmed       | Support technique, installation Docker, documentation             |

## Architecture

```
Client (site web Odoo) --> Assistant IA (n8n) --> API Odoo (/api/vet/...) --> module vet_clinic --> PostgreSQL
                                   ^--- rappels automatiques (workflow n8n planifié)
```

- `custom_addons/vet_clinic` : modèles `vet.animal` et `vet.visit`, vues, calendrier, API.
- `custom_addons/vet_vaccination` : carnet de vaccination.
- `workflows/` : exports JSON des workflows n8n.

## Lancer le projet

1. Installer Docker Desktop, Git et VS Code.
2. `git clone https://github.com/hejerfattoum152-boop/projet-erp-odoo-n8n.git`
3. `docker compose up -d --build`
4. Odoo : http://localhost:8069 (base `db_projet`) - n8n : http://localhost:5678
5. Applications > installer **Clinique Vétérinaire**.

## Clé d'API (obligatoire pour n8n)

Mode développeur > Paramètres > Technique > Paramètres système > Créer :
clé `vet_clinic.api_key`, valeur = chaîne aléatoire (`python -c "import secrets;print(secrets.token_urlsafe(32))"`).
Ne jamais publier cette valeur sur GitHub.

## Endpoints (en-tête `X-API-Key` obligatoire)

| Méthode | URL                                             | Rôle                                                        |
| ------- | ----------------------------------------------- | ----------------------------------------------------------- |
| GET     | `/api/vet/animal/search?owner_email=..&name=..` | retrouver un animal                                         |
| GET     | `/api/vet/availability?date=YYYY-MM-DD`         | créneaux libres                                             |
| POST    | `/api/vet/visit`                                | créer un RDV `{animal_id, date:"YYYY-MM-DD HH:MM", reason}` |
| GET     | `/api/vet/visits/upcoming?hours=24`             | RDV à rappeler                                              |
| POST    | `/api/vet/visit/<id>/reminder`                  | marquer le rappel envoyé                                    |

## Workflow Git

`git pull origin main` > `git checkout -b feature/ma-tache` > développer > commit > push > Pull Request.
Module `vet_clinic` développé par Slim Dawahi.
