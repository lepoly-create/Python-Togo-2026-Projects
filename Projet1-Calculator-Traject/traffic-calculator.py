from datetime import datetime
import json
# --- 1. CONSTANTES ---
FICHIER_HISTORIQUE = "historique.json"

TARIFS = {
    "zemidjan": {
        "base": 150,
        "km": 75,
        "majoration": 1.15
    },
    "taxi": {
        "base": 200,
        "km": 100,
        "majoration": 1.25
    }
}

# Plages horaires de pointe converties en décimal (7h30 -> 7.5)
# 08h45 -> 8.75 | 11h45 -> 11.75 | 13h00 -> 13.0 | 17h00 -> 17.0 | 19h00 -> 19.0
PLAGES_POINTE = [
    (7.0, 8.75),  # Matin
    (11.75, 13.0),  # Pause déjeuner
    (17.0, 19.0)  # Soir
]


# --- 2. FONCTIONS DE SAISIE ---

def demander_transport():
    while True:
        choix = input("Choisissez le transport (z = Zemidjan / t = Taxi) : ").strip().lower()
        if choix in ["z", "zemidjan"]:
            return "zemidjan"
        elif choix in ["t", "taxi"]:
            return "taxi"
        print("Erreur : veuillez entrer 'z' ou 't'.")


def demander_distance():
    while True:
        try:
            d = float(input("Distance du trajet (en km) : "))
            if d > 0:
                return d
            print("La distance doit être strictement positive.")
        except ValueError:
            print("Entrez un nombre valide.")


def demander_heure():
    while True:
        saisie = input("Heure du trajet (ex: 7:30): ").strip()
        try:
            # Si l'utilisateur utilise ':' (ex: 7:30)
            if ':' in saisie:
                parties = saisie.split(':')
                heures = float(parties[0])
                minutes = float(parties[1])
                # On convertit les minutes en fraction d'heure
                heure_decimal = heures + (minutes / 60)
            else:
                # Sinon, on essaie directement en float (ex: 7.5)
                heure_decimal = float(saisie)

            # Petite validation de bon sens (entre 0h et 24h)
            if 0 <= heure_decimal <= 24:
                return heure_decimal
            else:
                print("L'heure doit être comprise entre 0 et 24.")
        except (ValueError, IndexError):
            print("Format invalide. Utilisez '7:30' ou '7.5'.")

def heure_automatique():
    actu = datetime.now()
    return actu.hour + actu.minute / 60

def methode_de_choix_heure():
    while True:
        print("\nMode de choix de l'heure")
        print("1. Utiliser l'heure actuelle du systeme")
        print("2. Saisir votre heure manuellement")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            time = heure_automatique()
            return time
        elif choix == "2":
            return demander_heure()
        else:
            print("Entrez un choix invalide.")

# --- 3. LOGIQUE METIER ---

def est_heure_pointe(heure):
    for debut, fin in PLAGES_POINTE:
        if debut <= heure <= fin:
            return True
    return False

def charger_historique():

    try:
        with open("historique.json", "r") as hist:
            return json.load(hist)
    except FileNotFoundError:
        return []
def sauvegarder_historique(donnees):
    with open("historique.json", "w") as hist:
        json.dump(donnees, hist, indent=4 , ensure_ascii=False)


def calculer_prix(transport, distance, heure):
    infos = TARIFS[transport]

    # 1. Calcul du prix de base
    prix_base = infos["base"] + (infos["km"] * distance)

    # 2. Vérification de la majoration
    if est_heure_pointe(heure):
        prix_final = prix_base * infos["majoration"]
        est_pointe = True
    else:
        prix_final = prix_base
        est_pointe = False

    # 3. (Bonus) Arrondi au multiple de 25 FCFA le plus proche
    # Décommente les deux lignes ci-dessous si tu veux activer le bonus :
    prix_final = round(prix_final / 25) * 25
    print("(Arrondi appliqué au multiple de 25 FCFA)")

    return prix_base, prix_final, est_pointe


# --- 4. AFFICHAGE ET MAIN ---

def afficher_recap(transport, distance, heure, prix_base, prix_final, est_pointe):

    # Choix de l'emoji et du nom complet
    if transport == "zemidjan":
        nom = "Zemidjan (Taxi-Moto)"
    else:
        nom = "Taxi (Voiture)"

    # Affichage du statut heure de pointe
    statut_pointe = "OUI (Majoration appliquée)" if est_pointe else "NON (Tarif normal)"

    print("\n" + "=" * 50)
    print("           RÉCAPITULATIF DU TRAJET")
    print("=" * 50)
    print(f"Moyen de transport : {nom}")
    print(f"Distance           : {distance} km")
    print(f"Heure du trajet    : {heure:.2f}h")
    print(f"Heure de pointe    : {statut_pointe}")
    print("-" * 50)
    print(f"Prix de base       : {prix_base:,.2f} FCFA")
    if est_pointe:
        print(f"⚡ Majoration incluse : {prix_final:,.2f} FCFA (TTC)")
    else:
        print(f"Prix final         : {prix_final:,.2f} FCFA")
    print("=" * 50 + "\n")


def main():
    historique = charger_historique()
    #historique = []

    print("Bienvenue dans le Calculateur de Trajet Lomé !")

    while True:
        print("\n--- Menu Principal ---")
        print("1. Calculer un trajet")
        print("2. Afficher l'historique (Bonus)")
        print("3. Quitter")

        choix_menu = input("Votre choix : ").strip()

        if choix_menu == "3":
            sauvegarder_historique(historique)
            print("Merci d'avoir utilisé le calculateur. Bonne route !")
            break

        elif choix_menu == "1":
            # 1. Saisies utilisateur
            transport = demander_transport()
            distance = demander_distance()
            heure = methode_de_choix_heure()




            # 2. Calcul
            prix_base, prix_final, est_pointe = calculer_prix(transport, distance, heure)

            # 3. Affichage
            afficher_recap(transport, distance, heure, prix_base, prix_final, est_pointe)

            # 4. Sauvegarde dans l'historique (Bonus)
            historique.append({
                "transport": transport,
                "distance": distance,
                "heure": heure,
                "prix_base": prix_base,
                "prix_final": prix_final,
                "est_pointe": est_pointe
            })
            sauvegarder_historique(historique)

        elif choix_menu == "2":
            # Bonus historique
            if not historique:
                print("\nAucun trajet enregistré pour le moment.")
            else:
                print("\nHISTORIQUE DES TRAJETS :")
                for i, trajet in enumerate(historique, 1):
                    print(
                        f"{i}. {trajet['transport']} - {trajet['distance']}km à {trajet['heure']:.2f}h -> {trajet['prix_final']:,.2f} FCFA")

        else:
            print("Option invalide. Veuillez choisir 1, 2 ou 3.")


if __name__ == "__main__":
    main()