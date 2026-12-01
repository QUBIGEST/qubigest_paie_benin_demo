# qubigest - Portfolio Paie Démo Bénin

Démo simplifiée d'un module Odoo 20 pour la paie au Bénin.

> ⚠️ Version portfolio / démo.
> Le calcul réel CNSS / ITS n'est pas inclus. C'est une version simplifiée pour montrer la structure.

## Ce que montre la démo

- Modèle Odoo : `qubigest.paie.demo`
- Calcul automatique : `Brut = Base + Prime`
- Retenue démo : `5% du Brut`
- Net : `Brut - Retenue`
- Vues Liste + Formulaire
- Bouton Valider + Statut Brouillon / Validé
- Sécurité Odoo 20 : `ir.access.csv`

## Structure

qubigest_paie_demo/
**manifest**.py
**init**.py
models/
paie_demo.py/
views/
paie_demo_views.xml/
security/
ir.access.csv/

## Comment tester

1. Copier le dossier `qubigest_paie_demo` dans vos addons Odoo 20
2. Mettre à jour la liste des Apps
3. Installer `Paie Bénin (Démo) `
4. Aller dans menu `qubigest > Paie Démo`
5. Créer une fiche : Base 200000 + Prime 50000 = Brut 250000 / Net 237500

## Stack

Python, Odoo 20, PostgreSQL, XML, CSV

## Auteur

QUBIGEST™ - Emmanuel YELOU
