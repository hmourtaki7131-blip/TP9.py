from produit import Produit
from client import Client
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO


def choisir_base():
    print("\n===== CHOIX DE LA BASE DE DONNEES =====")
    print("1. SQLite")
    print("2. MySQL")

    choix = input("Votre choix : ")

    if choix == "1":
        return SQLiteDAO()

    elif choix == "2":
        return MySQLDAO()

    else:
        print("Choix invalide.")
        return None


def afficher_menu():
    print("\n========== GESTION BOUTIQUE ==========")
    print("1. Ajouter un produit")
    print("2. Lister les produits")
    print("3. Ajouter un client")
    print("4. Lister les clients")
    print("5. Rechercher un client par email")
    print("6. Modifier le prix d'un produit")
    print("0. Quitter")
    print("======================================")


def main():
    db = None

    try:
        db = choisir_base()

        if db is None:
            return

        print("\nConnexion reussie !")

        while True:
            afficher_menu()
            choix = input("Choisir une operation : ")

            try:
                # 1. Ajouter un produit
                if choix == "1":
                    nom = input("Nom du produit : ")
                    prix = float(input("Prix du produit : "))

                    if not nom.strip() or prix <= 0:
                        print("Nom ou prix invalide.")
                        continue

                    produit = Produit(None, nom, prix)
                    db.ajouter_produit(produit)

                # 2. Lister les produits
                elif choix == "2":
                    produits = db.lister_produits()

                    if produits:
                        for produit in produits:
                            print(produit)
                    else:
                        print("Aucun produit trouve.")

                # 3. Ajouter un client
                elif choix == "3":
                    nom = input("Nom du client : ")
                    email = input("Email du client : ")

                    if not nom.strip() or "@" not in email:
                        print("Nom ou email invalide.")
                        continue

                    client = Client(None, nom, email)
                    db.ajouter_client(client)

                # 4. Lister les clients
                elif choix == "4":
                    clients = db.lister_clients()

                    if clients:
                        for client in clients:
                            print(client)
                    else:
                        print("Aucun client trouve.")

                # 5. Rechercher un client
                elif choix == "5":
                    email = input("Email a rechercher : ")

                    client = db.rechercher_client(email)

                    if client:
                        print("Client trouve :")
                        print(client)
                    else:
                        print("Client introuvable.")

                # 6. Modifier le prix
                elif choix == "6":
                    id_produit = int(input("ID du produit : "))
                    nouveau_prix = float(
                        input("Nouveau prix : ")
                    )

                    if nouveau_prix <= 0:
                        print("Prix invalide.")
                        continue

                    db.modifier_prix(id_produit, nouveau_prix)

                # 0. Quitter
                elif choix == "0":
                    print("Au revoir !")
                    break

                else:
                    print("Choix invalide.")

            except ValueError:
                print("Erreur : veuillez saisir une valeur correcte.")

            except Exception as e:
                print("Erreur :", e)

    except Exception as e:
        print("Erreur de connexion :", e)

    finally:
        if db is not None:
            db.fermer()


if __name__ == "__main__":
    main()