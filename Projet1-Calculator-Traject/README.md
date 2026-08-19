# Calculateur de Trajet Zemidjan/Taxi

> Projet1 final du Challenge 30 Days of Python 2026 – PyCon Togo 

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Status](https://img.shields.io/badge/Status-Terminé-brightgreen)

## Description

Ce programme permet de calculer le prix d'un trajet à Lomé selon le moyen de transport choisi (**Zemidjan** ou **Taxi**) 
et l'heure de la journée. Il prend en compte les tarifs de base, le prix au kilomètre, et les majorations aux heures de pointe.

Ce projet a été réalisé dans le cadre du **Challenge 30 Days of Python 2026**, organisé par **Python Software Community Togo** en partenariat avec **Fata**.

## Fonctionnalités

- Choix du moyen de transport (Zemidjan ou Taxi)
- Saisie de la distance en kilomètres
- Heure : mode automatique (système) ou saisie manuelle
- Application automatique des majorations aux heures de pointe
- Affichage clair et détaillé du récapitulatif
- Arrondi du prix final au multiple de 25 FCFA le plus proche
- Historique des trajets sauvegardé
- Sortie d'urgence : tapez `q` à tout moment pour quitter proprement

## Prérequis

- Python 3.8 ou supérieur
- Aucune bibliothèque externe requise (uniquement la bibliothèque standard)

## Installation


```bash
# Clonez le dépôt
git clone https://github.com/lepoly-create/Python-Togo-2026-Projects.git

# Accédez au dossier
cd Projet1-Calculator-Traject

# Lancez le programme
python traffic_calculator.py

``` 
## Mode Demo + Captures d'écran 

Ici nous choissons 1 pour calculer le trajet , ensuite nous saisissons le nom du moyen de transport
et la distance a parcourue
![Premier choix](screen-demo/screen1.png)

Dans ce cas nous choisissons si l'heure actuelle sera pris en compte ou une heure quelconque et la nous
remarquons bien que nous ne sommes pas a une heure de pointe
![deuxieme choix](screen-demo/screen2.png)

ici nous remarquons belle et bien que nous sommes a une heure de pointe, donc la majoration 
est appliquée
![troisieme choix](screen-demo/screen3.png)

Et pour terminer , voila l'historique que nous avons prie le temps de bien construire avec
la bibliotheque nommée `rich`  de python .

![notre historique](screen-demo/screen4.png)

NB: pour quitter momentanément ou vous etes bloqué dans le terminal n'hésitez pas a entrer q suivi de la touche ENTER pour sortir ...


## Auteur

**Nom complet :** AMEGADJIN Komlan Josue

**Date :** 18 août 2026

**Projets réalisés dans le cadre du Challenge 30 Days of Python 2026**

---

### Contact

- **Fata :** [profile fata](https://fata.app/@komlan)
- **GitHub :** [amegadjin-josue](https://github.com/lepoly-create/)
- **Email :** amegadjinkomlanjosue@gmail.com

---

### À propos

Je suis un développeur Web et passionné de Python , actuellement en formation en Génie Logiciel.

Ce projet est le fruit de mon apprentissage et de ma persévérance. J'ai particulièrement apprécié travailler sur :
- La gestion des données avec JSON
- L'application de la majoration ou non
- mais je pense appliquer pour la prochaine fois un systeme intelligent pour permettre de déterminé la distance parcouru et a durée consommé , meme le caburant bref , la gestion du moyen de transport et pour ce qui concerne la santé du conducteur aussi pourquoi pas 

Merci d'avoir pris le temps de découvrir mon travail !



