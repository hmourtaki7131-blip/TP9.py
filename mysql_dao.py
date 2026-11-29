import mysql.connector
from produit import Produit
from client import Client


class MySQLDAO:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234567890",
            database="boutique"
        )
        self.creer_tables()

    def creer_tables(self):
        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(100) NOT NULL,
                prix FLOAT NOT NULL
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

    def ajouter_produit(self, produit):
        cursor = self.conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
                (produit.nom, produit.prix)
            )
            self.conn.commit()
            print("Produit ajoute avec succes.")

        except mysql.connector.Error as e:
            print("Erreur :", e)

        finally:
            cursor.close()

    def lister_produits(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM produits")
        lignes = cursor.fetchall()
        cursor.close()

        return [Produit(*ligne) for ligne in lignes]

    def ajouter_client(self, client):
        cursor = self.conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO clients (nom, email) VALUES (%s, %s)",
                (client.nom, client.email)
            )
            self.conn.commit()
            print("Client ajoute avec succes.")

        except mysql.connector.Error as e:
            print("Erreur :", e)

        finally:
            cursor.close()

    def lister_clients(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM clients")
        lignes = cursor.fetchall()
        cursor.close()

        return [Client(*ligne) for ligne in lignes]

    def rechercher_client(self, email):
        cursor = self.conn.cursor()

        cursor.execute(
            "SELECT * FROM clients WHERE email = %s",
            (email,)
        )

        ligne = cursor.fetchone()
        cursor.close()

        if ligne:
            return Client(*ligne)

        return None

    def modifier_prix(self, id, nouveau_prix):
        cursor = self.conn.cursor()

        try:
            cursor.execute(
                "UPDATE produits SET prix = %s WHERE id = %s",
                (nouveau_prix, id)
            )

            self.conn.commit()

            if cursor.rowcount > 0:
                print("Prix modifie avec succes.")
            else:
                print("Produit introuvable.")

        except mysql.connector.Error as e:
            print("Erreur :", e)

        finally:
            cursor.close()

    def fermer(self):
        self.conn.close()