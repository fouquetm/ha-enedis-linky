# ha-enedis-linky

Integration Home Assistant pour récupérer la consommation journalière Linky via Enedis Data Connect.

## Prérequis

- Home Assistant avec URL publique HTTPS (DuckDNS, reverse proxy, nom de domaine)
- Créer une application sur https://datahub-enedis.fr/data-connect/ avec redirect URI : `https://<votre-domaine>/auth/external/callback`
- Récupérer `client_id` et `client_secret` (optionnel : peuvent être fournis via le manifest ou l'UI)
- Connaître votre **PDL (usage_point_id)** (14 chiffres)

## Installation

### HACS
- Ajouter le dépôt en tant que "Integration"
- Installer via HACS
- Redémarrer Home Assistant

### Manuelle
- Copier `custom_components/enedis_linky/` dans votre dossier `custom_components`
- Redémarrer Home Assistant

## Configuration

- Paramètres → Appareils et services → Ajouter une intégration → Enedis Linky
- Saisir le PDL, puis autoriser Enedis via la page d'authentification

## Notes

- Les données sont généralement disponibles avec 24–48h de délai.
- Respectez la fréquence d'appels (par défaut toutes les 6h).