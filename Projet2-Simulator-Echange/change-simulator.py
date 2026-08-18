import json
import requests
from rich.console import Console
from rich.table import Table


# Exception pour la sortie d'urgence
class SortieDemandee(Exception):
    pass

# CONSTNTES

TAUX_FIXES = {
    "EUR": 655.96, #Euro
    "USD": 558.26, #Dollar américain
    "CAD": 407.60, #Dollar canadien
    "CHF": 707.49, #Franc suisse
    "NGN": 0.3655,  #Naira nigérian
    "CNY": 77.88, #Yuan chinois
    "GHS": 53.52 #Cedi ghanéen
}


FRAIS_DE_CHANGE = 0.01

FICHIER_HISTORIQUE = "historique_change.json"

def get_taux_direct():
    url = "https://raw.githubusercontent.com/ismartcoding/currency-api/main/latest/data.json"
    try:
        reponse = requests.get(url, timeout=5) #timeot permet d'éviter une attente infini
        reponse.raise_for_status()
        format_json = reponse.json()

        #essayons de récuperer le taux USD a FCFA
        taux_usd_xof = format_json["quotes"]["XOF"]

        #devises restreintes

        devises = ["EUR", "USD", "CAD", "CHF", "NGN", "CNY", "GHS"]

        taux_fcfa = {}

        for d in devises:
            taux_usd_devise = format_json["quotes"][d]

            taux_fcfa[d] = (taux_usd_xof  / taux_usd_devise)

        return taux_fcfa
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors de la récupération des  taux: {e}")
        return None
    except KeyError as e:
        print(f"Donnée manquante dans l'API : {e}")
        return None

def choix_de_mode_taux():
    while True:

        print("\n--- Mode des taux de change ---")
        print("1. Utiliser les taux fixes (hors ligne)")
        print("2. Utiliser les taux en direct (nécessite Internet)")
        choix_taux = input("Votre choix (1 ou 2) : ")

        if choix_taux == "q":
            raise SortieDemandee()
        if choix_taux == "2":
            taux_utilises = get_taux_direct()
            if taux_utilises is not None:
                print("Taux en direct chargés avec succès !")
                return taux_utilises
            else:
                print("Echec")
                return TAUX_FIXES
        elif choix_taux == "1":
            print("Taux fixes sélectionnés.")
            return TAUX_FIXES
        else:
            print("Choix invalide. Entrez 1, 2.")




# 2. FONCTIONS DE SAISIE

def demander_devise(taux_utilises):
    liste_devises = list(taux_utilises.keys())
    while True:
        print("\n--- Devises disponibles ---")

        for i, code in enumerate(liste_devises, 1):
            print(f"{i}. {code} (1 {code} = {taux_utilises[code]:.2f} FCFA)")
        choix = input("Choisissez la devise de destination: ").strip()
        if choix == "q":
            raise SortieDemandee()
        try:

            index = int(choix) - 1
            if 0 <= index < len(liste_devises):
                return liste_devises[index]
            else:
                print(f"Choix invalide. Entrez un nombre entre 1 et {len(liste_devises)}.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")


def demander_montant():
    while True:
        saisie = input("Entrez votre montant en FCFA : ")
        if saisie == "q":
            raise SortieDemandee()
        try:
            montant = float(saisie)
            if montant > 0:
                return montant
            else:
                print("Le montant doit être strictement positif.")
        except ValueError:
            print("Entrez un nombre valide (exple: 50000).")

#3. LOGIQUE METIER

def convertir(montant_fcfa, devise, taux_utilises):
    taux = taux_utilises[devise]
    montant_brut = montant_fcfa / taux
    montant_net = montant_brut * (1 - FRAIS_DE_CHANGE)
    return montant_brut, montant_net


def charger_historique():
    try:
        with open(FICHIER_HISTORIQUE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def sauvegarder_historique(donnees):
    with open(FICHIER_HISTORIQUE, "w", encoding="utf-8") as f:
        json.dump(donnees, f, indent=4, ensure_ascii=False)


# 5. AFFICHAGE

def historique_style(historique):
    if not historique:
        print("\nAucune conversion enregistrée.")
        return
    console = Console()

    table = Table(title="Historique des conversions", style="bright_blue")

    # Ajout des colonnes (avec couleurs et styles)
    table.add_column("N°", style="cyan", no_wrap=True)
    table.add_column("Devise", style="green")
    table.add_column("Montant (FCFA)", justify="right", style="yellow")
    table.add_column("Reçu", justify="right", style="magenta")
    table.add_column("Taux", justify="right", style="white")

    couleurs = {
        "EUR": "green",
        "USD": "yellow",
        "CAD": "blue",
        "CHF": "magenta",
        "NGN": "red",
        "CNY": "cyan",
        "GHS": "white"
    }

    for i , conv in enumerate(historique, 1):
        devise = conv['devise']
        devise_couleur = couleurs.get(devise)
        table.add_row(
            str(i),
            f"[{devise_couleur}]{conv['devise']} [/{devise_couleur}]" ,
            f"{conv['montant_fcfa']:,.0f} FCFA ",
            f"{conv['montant_net']:,.2f} {conv['devise']}",
            f"{conv['taux']:,.2f}"
        )

    total = sum(conv['montant_fcfa'] for conv in historique)
    table.add_section()
    table.add_row(
        "",
        "[bold]Total[/bold]",
        f"[bold]{total:,.0f}[/bold]",
        "",
        ""
    )

    console.print(table)

def afficher_recap(devise, montant_fcfa, montant_brut, montant_net, taux_utilises):

    print("\n" + "=" * 50)
    print("         RÉSULTAT DE LA CONVERSION")
    print("=" * 50)
    print(f"Montant entrée : {montant_fcfa:,.0f} FCFA")
    print(f"Devise cible    : {devise}")
    print(f"Taux de change  : 1 {devise} = {taux_utilises[devise]:.2f} FCFA")
    print("-" * 50)
    print(f"Montant brut    : {montant_brut:.2f} {devise}")
    print(f"Frais de change     : {round((montant_brut * FRAIS_DE_CHANGE) , 2) } {devise}")
    print(f"Montant net     : {montant_net:.2f} {devise}  (montant reçu)")
    print("=" * 50 + "\n")



def main():
    historique = charger_historique()
    print("Bienvenue dans le Simulateur de Change FCFA !")

    # Choix du mode de taux
    try:
        taux_utilises = choix_de_mode_taux()
    except SortieDemandee:
        sauvegarder_historique(historique)
        print("Sortie demandée. Données sauvegardées.")
        return

    while True:
        print("\n--- Menu Principal ---")

        print("1. Effectuer une conversion")
        print("2. Afficher l'historique")
        print("3. Quitter")

        choix = input("Votre choix : ").strip()

        if choix in ("3", "q"):
            sauvegarder_historique(historique)
            print("Merci d'avoir utilisé le simulateur.!")
            break

        elif choix == "1":
            try:
                devise = demander_devise(taux_utilises)
                montant_fcfa = demander_montant()
            except SortieDemandee:
                sauvegarder_historique(historique)
                print("Sortie demandée. Données sauvegardées.")
                return

            montant_brut, montant_net = convertir(montant_fcfa, devise, taux_utilises)

            afficher_recap(devise, montant_fcfa, montant_brut, montant_net, taux_utilises)

            historique.append({
                "devise": devise,
                "montant_fcfa": montant_fcfa,
                "montant_brut": montant_brut,
                "montant_net": montant_net,
                "taux": taux_utilises[devise]
            })
            sauvegarder_historique(historique)

        elif choix == "2":
            historique_style(historique)

        else:
            print("Option invalide. Choisissez 1, 2 ou 3.")


if __name__ == "__main__":
    main()