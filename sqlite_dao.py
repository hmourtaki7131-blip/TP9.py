import sqlite3
from produit import Produit
from client import Client


class SQLiteDAO:

    def __init__(self):
        self.conn = sqlite3.connect("boutique.db")
        self.creer_tables()

    def creer_tables(self):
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

    # Ajouter un produit
    def ajouter_produit(self, produit):
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO produits (nom, prix) VALUES (?, ?)",
                (produit.nom, produit.prix)
            )
            self.conn.commit()
            print("Produit ajoute avec succes.")

        except sqlite3.Error as e:
            print("Erreur :", e)

    # Lister les produits
    def lister_produits(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM produits")
        lignes = cursor.fetchall()

        produits = []
        for ligne in lignes:
            produits.append(Produit(*ligne))

        return produits

    # Ajouter un client
    def ajouter_client(self, client):
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO clients (nom, email) VALUES (?, ?)",
                (client.nom, client.email)
            )
            self.conn.commit()
            print("Client ajoute avec succes.")

        except sqlite3.Error as e:
            print("Erreur :", e)

    # Lister les clients
    def lister_clients(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM clients")
        lignes = cursor.fetchall()

        clients = []
        for ligne in lignes:
            clients.append(Client(*ligne))

        return clients

    # Rechercher un client par email
    def rechercher_client(self, email):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM clients WHERE email = ?",
            (email,)
        )
        ligne = cursor.fetchone()

        if ligne:
            return Client(*ligne)

        return None

    # Modifier le prix d'un produit
    def modifier_prix(self, id, nouveau_prix):
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "UPDATE produits SET prix = ? WHERE id = ?",
                (nouveau_prix, id)
            )
            self.conn.commit()

            if cursor.rowcount > 0:
                print("Prix modifie avec succes.")
            else:
                print("Produit introuvable.")

        except sqlite3.Error as e:
            print("Erreur :", e)

    # Fermer la connexion
    def fermer(self):
        self.conn.close()