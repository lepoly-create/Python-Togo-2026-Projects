from datetime import datetime
import json

from rich.console import Console
from rich.table import Table


class SortieMomentanee(Exception):
    pass

#1. CONSTANTES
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

PLAGES_POINTE = [
    (7.0, 8.75),  # Matin
    (11.75, 13.0),  # Pause déjeuner
    (17.0, 19.0)  # Soir
]


#2. FONCTIONS DE SAISIE

def demander_transport():
    while True:
        choix = input("Choisissez le transport (z = Zemidjan / t = Taxi) : ").strip().lower()
        if choix == "q":
            raise SortieMomentanee()
        if choix in ["z", "zemidjan"]:
            return "zemidjan"
        elif choix in ["t", "taxi"]:
            return "taxi"
        print("Erreur : veuillez entrer 'z' ou 't'.")


def demander_distance():
    while True:
        p = input("Distance du trajet (en km) : ")
        if p == "q":
            raise SortieMomentanee()
        try:
            d = float(p)
            if d > 0:
                return d
            print("La distance doit être strictement positive.")
        except ValueError:
            print("Entrez un nombre valide.")



def demander_heure():
    while True:
        saisie = input("Heure du trajet (ex: 7:30): ").strip()
        if saisie == "q":
            raise SortieMomentanee()
        try:
            if (':' in saisie and ':' in saisie[2] or ':' in saisie[1]):
                parties = saisie.split(':')
                heures = float(parties[0])
                minutes = float(parties[1])
                heure_decimal = heures + (minutes / 60)
            else:
                heure_decimal = float(saisie)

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
        print("q. pour quitter")
        choix = input("Votre choix : ").strip()

        if choix == "q":
            raise SortieMomentanee()
        if choix == "1":
            time = heure_automatique()
            return time
        elif choix == "2":
            return demander_heure()
        else:
            print("Entrez un choix invalide.")


# 3. LOGIQUE METIER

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

    prix_base = infos["base"] + (infos["km"] * distance)

    if est_heure_pointe(heure):
        prix_final = prix_base * infos["majoration"]
        est_pointe = True
    else:
        prix_final = prix_base
        est_pointe = False
    prix_final = round(prix_final / 25) * 25
    print("(Arrondi appliqué au multiple de 25 FCFA)")

    return prix_base, prix_final, est_pointe


# 4. AFFICHAGE
def historique_style(historique):
    if not historique:
        print("\nAucun trajet enregistré.")
        return

    console = Console()
    table = Table(title="Historique des Trajets", style="bright_blue")

    table.add_column("N°", style="cyan", no_wrap=True, width=4)
    table.add_column("Transport", style="green", width=12)
    table.add_column("Distance (km)", justify="right", style="yellow", width=12)
    table.add_column("Heure", justify="right", style="magenta", width=10)
    table.add_column("Prix final", justify="right", style="white", width=15)
    table.add_column("Majoration", justify="center", style="red", width=12)

    couleurs_transport = {
        "zemidjan": "yellow",
        "taxi": "green"
    }

    noms_transport = {
        "zemidjan": "Zemidjan",
        "taxi": "Taxi"
    }


    for i, trajet in enumerate(historique, 1):
        transport = trajet['transport']
        couleur = couleurs_transport.get(transport, "white")
        nom_affichable = noms_transport.get(transport, transport)

        # Statut de la majoration
        statut_majoration = "OUI" if trajet.get('est_pointe', False) else "NON"

        table.add_row(
            str(i),
            f"[{couleur}]{nom_affichable}[/{couleur}]",
            f"{trajet['distance']:.1f}",
            f"{trajet['heure']:.2f}h",
            f"{trajet['prix_final']:,.0f} FCFA",
            statut_majoration
        )


    total = sum(trajet['prix_final'] for trajet in historique)
    total_km_parcourue = sum(trajet['distance'] for trajet in historique)
    table.add_section()
    table.add_row(
        "",
        "[bold]Total[/bold]",
        f"[bold]{total_km_parcourue} Km[/bold]",
        "",
        f"[bold]{total:,.0f} FCFA[/bold]",
        ""
    )

    console.print(table)


def afficher_recap(transport, distance, heure, prix_base, prix_final, est_pointe):

    if transport == "zemidjan":
        nom = "Zemidjan (Taxi-Moto)"
    else:
        nom = "Taxi (Voiture)"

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
        print(f"Majoration incluse : {prix_final:,.2f} FCFA (TTC)")
    else:
        print(f"Prix final         : {prix_final:,.2f} FCFA")
    print("=" * 50 + "\n")


def main():
    historique = charger_historique()
    #historique = []

    print("Bienvenue dans le Calculateur de Trajet Lomé")

    while True:
        print("\n--- Menu Principal ---")
        print("1. Calculer un trajet")
        print("2. Afficher l'historique")
        print("3. Quitter")

        choix_menu = input("Votre choix : ").strip()

        if choix_menu == "3" or choix_menu.lower() == "q":
            sauvegarder_historique(historique)
            print("Merci d'avoir utilisé le calculateur. TCHIAO")
            break

        elif choix_menu == "1":
            try:
                transport = demander_transport()
                distance = demander_distance()
                heure = methode_de_choix_heure()
            except SortieMomentanee:
                sauvegarder_historique(historique)
                return
            prix_base, prix_final, est_pointe = calculer_prix(transport, distance, heure)

            afficher_recap(transport, distance, heure, prix_base, prix_final, est_pointe)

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
            historique_style(historique)

        else:
            print("Option invalide. Veuillez choisir 1, 2 ou 3.")


if __name__ == "__main__":
    main()