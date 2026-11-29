from mysql_dao import MySQLDAO

try:
    db = MySQLDAO()

    print("Connexion MySQL reussie !")
    print("Tables creees avec succes.")

    db.fermer()

except Exception as e:
    print("Erreur :", e)