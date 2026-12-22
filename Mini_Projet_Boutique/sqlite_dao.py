
import sqlite3

from models import Produit, Client


class SQLiteDAO:

    def __init__(self, database="boutique.db"):
        self.database = database
        self.conn = None

    # Connexion à la base de données
    def connecter(self):
        try:
            self.conn = sqlite3.connect(self.database)
            self.creer_tables()
            print("Connexion SQLite réussie.")

        except sqlite3.Error as e:
            print("Erreur de connexion SQLite :", e)
            raise

    # Création des tables
    def creer_tables(self):
        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produits (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    prix REAL NOT NULL
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE
                )
            """)

            self.conn.commit()

        except sqlite3.Error as e:
            self.conn.rollback()
            print("Erreur de création des tables :", e)
            raise

    # Ajouter un produit
    def ajouter_produit(self, produit):
        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                INSERT INTO produits (nom, prix)
                VALUES (?, ?)
            """, (produit.nom, produit.prix))

            self.conn.commit()

            print("Produit ajouté avec succès.")

        except sqlite3.Error as e:
            self.conn.rollback()
            print("Erreur lors de l'ajout du produit :", e)

    # Lister les produits
    def lister_produits(self):
        try:
            cursor = self.conn.cursor()

            cursor.execute("SELECT * FROM produits")

            lignes = cursor.fetchall()

            produits = []

            for ligne in lignes:
                produit = Produit(
                    ligne[0],
                    ligne[1],
                    ligne[2]
                )
                produits.append(produit)

            return produits

        except sqlite3.Error as e:
            print("Erreur lors de la lecture des produits :", e)
            return []

    # Ajouter un client
    def ajouter_client(self, client):
        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                INSERT INTO clients (nom, email)
                VALUES (?, ?)
            """, (client.nom, client.email))

            self.conn.commit()

            print("Client ajouté avec succès.")

        except sqlite3.Error as e:
            self.conn.rollback()
            print("Erreur lors de l'ajout du client :", e)

    # Lister les clients
    def lister_clients(self):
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

        except sqlite3.Error as e:
            print("Erreur lors de la lecture des clients :", e)
            return []

    # Rechercher un client par email
    def rechercher_client(self, email):
        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                SELECT * FROM clients
                WHERE email = ?
            """, (email,))

            ligne = cursor.fetchone()

            if ligne:
                return Client(
                    ligne[0],
                    ligne[1],
                    ligne[2]
                )

            return None

        except sqlite3.Error as e:
            print("Erreur lors de la recherche :", e)
            return None

    # Modifier le prix d'un produit
    def modifier_prix(self, id_produit, nouveau_prix):
        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                UPDATE produits
                SET prix = ?
                WHERE id = ?
            """, (nouveau_prix, id_produit))

            self.conn.commit()

            if cursor.rowcount > 0:
                print("Prix modifié avec succès.")
            else:
                print("Produit introuvable.")

        except sqlite3.Error as e:
            self.conn.rollback()
            print("Erreur lors de la modification :", e)

    # Fermer la connexion
    def fermer(self):
        if self.conn:
            self.conn.close()
            self.conn = None
            print("Connexion SQLite fermée.")
