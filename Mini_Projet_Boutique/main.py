
from models import Produit, Client
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO


def choisir_base():

    print("\n===== CHOIX DE LA BASE DE DONNÉES =====")
    print("1. SQLite")
    print("2. MySQL")

    choix = input("Votre choix : ")

    if choix == "1":
        dao = SQLiteDAO()

    elif choix == "2":
        password = input("Mot de passe MySQL : ")

        dao = MySQLDAO(
            host="localhost",
            user="root",
            password=password,
            database="boutique"
        )

    else:
        print("Choix invalide.")
        return None

    try:
        dao.connecter()
        return dao

    except Exception:
        print("Impossible de se connecter à la base.")
        return None


def afficher_menu():

    print("\n========== GESTION DE BOUTIQUE ==========")
    print("1. Ajouter un produit")
    print("2. Lister les produits")
    print("3. Ajouter un client")
    print("4. Lister les clients")
    print("5. Rechercher un client par email")
    print("6. Modifier le prix d'un produit")
    print("7. Quitter")


def main():

    dao = choisir_base()

    if dao is None:
        return

    try:

        while True:

            afficher_menu()

            choix = input("Choisissez une opération : ")

            # Ajouter un produit
            if choix == "1":

                nom = input("Nom du produit : ")

                try:
                    prix = float(input("Prix du produit : "))

                    if prix < 0:
                        print("Le prix ne peut pas être négatif.")
                        continue

                except ValueError:
                    print("Veuillez saisir un prix valide.")
                    continue

                produit = Produit(None, nom, prix)

                dao.ajouter_produit(produit)

            # Lister les produits
            elif choix == "2":

                produits = dao.lister_produits()

                print("\n===== LISTE DES PRODUITS =====")

                if not produits:
                    print("Aucun produit trouvé.")

                for produit in produits:
                    print(produit)

            # Ajouter un client
            elif choix == "3":

                nom = input("Nom du client : ")
                email = input("Email du client : ")

                client = Client(None, nom, email)

                dao.ajouter_client(client)

            # Lister les clients
            elif choix == "4":

                clients = dao.lister_clients()

                print("\n===== LISTE DES CLIENTS =====")

                if not clients:
                    print("Aucun client trouvé.")

                for client in clients:
                    print(client)

            # Rechercher un client
            elif choix == "5":

                email = input("Email à rechercher : ")

                client = dao.rechercher_client(email)

                if client:
                    print("Client trouvé :")
                    print(client)

                else:
                    print("Aucun client trouvé.")

            # Modifier le prix
            elif choix == "6":

                try:
                    id_produit = int(input("ID du produit : "))
                    nouveau_prix = float(input("Nouveau prix : "))

                    if nouveau_prix < 0:
                        print("Le prix ne peut pas être négatif.")
                        continue

                except ValueError:
                    print("Veuillez saisir des valeurs numériques valides.")
                    continue

                dao.modifier_prix(id_produit, nouveau_prix)

            # Quitter
            elif choix == "7":

                print("Fermeture de l'application.")
                break

            else:
                print("Choix invalide.")

    finally:
        dao.fermer()


if __name__ == "__main__":
    main()
