# Simulateur de Change FCFA / Devises

> Projet2 final du Challenge 30 Days of Python 2026 – PyCon Togo

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Status](https://img.shields.io/badge/Status-Partiel@Terminé-brightgreen)
![API](https://img.shields.io/badge/API-Taux%20directs-green)
![Rich](https://img.shields.io/badge/UI-Rich-orange)

## Description

Ce simulateur permet de convertir le FCFA (XOF) vers **7 devises internationales** : 
**EUR, USD, CAD, CHF, NGN, CNY, GHS**. Il applique des frais de change de 1% et garde un historique des conversions effectuées.

Les taux de change peuvent être utilisés en **mode fixe** (hors ligne) ou en **mode direct** (récupération en temps réel via une API publique). L'affichage de l'historique est stylé avec la bibliothèque **Rich** dans le terminal.

Ce projet a été réalisé dans le cadre du **Challenge 30 Days of Python 2026**, organisé par **Python Software Community Togo** en partenariat avec **Fata**.

---

## Fonctionnalités

### Fonctionnalités principales
- Menu interactif avec **7 devises disponibles**
- Calcul automatique du montant brut, des frais (1%) et du montant net reçu
- **Deux modes de taux** :
  - **Taux fixes** (hors ligne, conformes à l'énoncé)
  - **Taux en direct** (via l'API publique `currency-api`)
- Historique persistant dans un fichier **JSON**
- Affichage élégant de l'historique avec la bibliothèque **Rich**
- Sortie d'urgence : tapez `q` à tout moment pour quitter proprement

### Fonctionnalités ajoutées
- Récupération des taux en direct via API (module `requests`)
- Affichage stylé de l'historique avec **Rich**
- Historique persistant avec un fichier JSON
- Sortie d'urgence accessible à tout moment (`q`)
- Formattage des montants avec séparateur de milliers et 2 décimales
- Gestion des erreurs réseau avec une redirection vers le taux fixes

---

## Prérequis et Installation des dépendances

- **Python 3.8** ou supérieur
- Bibliothèques Python (à installer) :
  - `requests` → pour les taux en direct
  - `rich` → pour l'affichage stylé


```bash
# Clonez le dépôt
git clone https://github.com/lepoly-create/Python-Togo-2026-Projects.git
# installer Rich
pip install requests rich
# Accédez au dossier
cd Projet2-Simulator-Echange

# Lancez le programme
python change-simulator.py
```


### PHASE DE DEMO
### Mode 1
![premiere affichage ](screen-demo/screen1.png)
Choisissons premierement le choix 1 . pour les taux fixes
![deuxieme affichage ](screen-demo/screen2.png)
Effectuons alors une conversion de 50000 FCFA vers l'EURO
![troisieme affichage ](screen-demo/screen3.png)

### Mode 2

ici nous allons choisir pour les taux de devises en direct via l'API publique
![quatrieme affichage ](screen-demo/screen4.png)

au final nous avons ceci:
![cinquieme affichage ](screen-demo/screen5.png)

mais nous remarquons brievement que les montrants net des deux modes n'ont pas différé car actuellement l'EURO est un peu stable mais si ca arrivait a chuter , nous allons remarquer une baisse considérable de notre montant
A présent, voila un peu l'Historique de nos échanges jusqu'a lors :
![sixieme affichage ](screen-demo/screen6.png)

### NB: 
Ce projet ne s'est pas réelement ou totalement terminé suivant son CDC car il me faut l'intégrer
comme une application web et la je dois implémenter les fonctionnalités de 
FastAPI , ce que j'ai pas réalisé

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
- La récupération de données en temps réel via API

Merci d'avoir pris le temps de découvrir mon travail !
