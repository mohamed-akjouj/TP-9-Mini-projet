
import mysql.connector
from mysql.connector import Error

from models import Produit, Client


class MySQLDAO:

    def __init__(self, host="localhost", user="root",
                 password="", database="boutique"):

        self.config = {
            "host": host,
            "user": user,
            "password": password,
            "database": database
        }

        self.conn = None

    # Connexion à MySQL
    def connecter(self):
        try:
            self.conn = mysql.connector.connect(**self.config)

            self.creer_tables()

            print("Connexion MySQL réussie.")

        except Error as e:
            print("Erreur de connexion MySQL :", e)
            raise

    # Création des tables
    def creer_tables(self):
        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(100) NOT NULL,
                    prix DECIMAL(10,2) NOT NULL
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(100) NOT NULL,
                    email VARCHAR(150) NOT NULL UNIQUE
                )
            """)

            self.conn.commit()
            cursor.close()

        except Error as e:
            self.conn.rollback()
            print("Erreur de création des tables :", e)
            raise

    # Ajouter un produit
    def ajouter_produit(self, produit):
        cursor = None

        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                INSERT INTO produits (nom, prix)
                VALUES (%s, %s)
            """, (produit.nom, produit.prix))

            self.conn.commit()

            print("Produit ajouté avec succès.")

        except Error as e:
            self.conn.rollback()
            print("Erreur lors de l'ajout du produit :", e)

        finally:
            if cursor:
                cursor.close()

    # Lister les produits
    def lister_produits(self):
        cursor = None

        try:
            cursor = self.conn.cursor()

            cursor.execute("SELECT * FROM produits")

            lignes = cursor.fetchall()

            produits = []

            for ligne in lignes:
                produit = Produit(
                    ligne[0],
                    ligne[1],
                    float(ligne[2])
                )

                produits.append(produit)

            return produits

        except Error as e:
            print("Erreur de lecture des produits :", e)
            return []

        finally:
            if cursor:
                cursor.close()

    # Ajouter un client
    def ajouter_client(self, client):
        cursor = None

        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                INSERT INTO clients (nom, email)
                VALUES (%s, %s)
            """, (client.nom, client.email))

            self.conn.commit()

            print("Client ajouté avec succès.")

        except Error as e:
            self.conn.rollback()
            print("Erreur lors de l'ajout du client :", e)

        finally:
            if cursor:
                cursor.close()

    # Lister les clients
    def lister_clients(self):
        cursor = None

        try:
            cursor = self.conn.cursor()

            cursor.execute("SELECT * FROM clients")

            lignes = cursor.fetchall()

            clients = []

            for ligne in lignes:
                client = Client(
                    ligne[0],
                    ligne[1],
                    ligne[2]
                )

                clients.append(client)

            return clients

        except Error as e:
            print("Erreur de lecture des clients :", e)
            return []

        finally:
            if cursor:
                cursor.close()

    # Rechercher un client par email
    def rechercher_client(self, email):
        cursor = None

        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                SELECT * FROM clients
                WHERE email = %s
            """, (email,))

            ligne = cursor.fetchone()

            if ligne:
                return Client(
                    ligne[0],
                    ligne[1],
                    ligne[2]
                )

            return None

        except Error as e:
            print("Erreur de recherche :", e)
            return None

        finally:
            if cursor:
                cursor.close()

    # Modifier le prix d'un produit
    def modifier_prix(self, id_produit, nouveau_prix):
        cursor = None

        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                UPDATE produits
                SET prix = %s
                WHERE id = %s
            """, (nouveau_prix, id_produit))

            self.conn.commit()

            if cursor.rowcount > 0:
                print("Prix modifié avec succès.")
            else:
                print("Produit introuvable.")

        except Error as e:
            self.conn.rollback()
            print("Erreur de modification :", e)

        finally:
            if cursor:
                cursor.close()

    # Fermer la connexion
    def fermer(self):
        if self.conn and self.conn.is_connected():
            self.conn.close()
            self.conn = None
            print("Connexion MySQL fermée.")
