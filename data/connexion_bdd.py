# Ce fichier sert uniquement a la connexion a la base de donnees qui est une bdd sqlite

import sqlite3

DB_NAME = "data/monbudget.db" # defini le nom et l'emplacement de la base de donnees

def get_connection():
    """
Fonction de connexion a la base de donnees sqlite aue je vais appeler dans le fichier de creation de la base de donnees et dans les fichiers ou j'ai besoin d'acceder a la base de donnees.
    """
       # C'est ici que se cree la bdd, lorsqu'on va appeler la fonction (Si elle n'existe pas)
    conn = sqlite3.connect(DB_NAME)   
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn
