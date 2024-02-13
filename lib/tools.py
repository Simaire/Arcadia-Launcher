#tools.py by Simaire v-1.0.0
debug = {"programe":"tools.py", "version": "1", "author": "Simaire"}   # Informations du fichier

import os
import uuid
import datetime

# Classe pour gérer les opérations binaires sur les fichiers
class binary():
    def write(data: str, path: str):
        # Écriture des données dans un fichier binaire
        with open(path, "wb") as f:
            f.write(data)
        f.close()

    def read(path: str):
        # Lecture des données depuis un fichier binaire
        with open(path, "rb") as f:
            data = f.read()
        f.close()
        return(data)

# Classe pour gérer d'autres fonctionnalités
class other():
    def uuid(data: str):
        # Génère et retourne un identifiant UUID basé sur la donnée fournie
        return(str(uuid.uuid5(uuid.uuid4(), data)))
    
    def date():
        # Retourne la date actuelle sous forme de chaîne de caractères
        return(str(datetime.date.today()))
