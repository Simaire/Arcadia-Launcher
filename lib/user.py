#user.py by Simaire v-1.0.0
debug = {"programe":"user.py", "version": "1", "author": "Simaire"}  # Informations du fichier

import json
import os
import sys

# Chargement des données de bibliothèque depuis un fichier JSON
with open(os.path.join(os.path.dirname(__file__), 'cache/libdata.temp'), 'r') as file:
    libdata = json.load(file)  # Chargement des données JSON
    file.close()
sys.path.append(libdata["path"])  # Ajout du chemin au chemin système pour permettre l'importation de modules depuis ce chemin

# Importation de modules personnalisés depuis les bibliothèques
import lib.db
import lib.debug as debug

# Classe pour gérer l'utilisateur actuel
class currentuser():
    # Vérification et création du répertoire de cache s'il n'existe pas
    if os.path.exists(libdata["path"]+'/lib/cache/') == False:
        os.mkdir(libdata["path"]+"/lib/cache/")

    def set(data: json):
        # Écriture des données de l'utilisateur actuel dans un fichier temporaire JSON
        with open(libdata["path"]+'/lib/cache/currentuser.temp', 'w') as file:
            json.dump(data, file, sort_keys=True, indent=4)
            file.close()

    def get():
        try:
            # Récupération des données de l'utilisateur actuel depuis le fichier temporaire JSON
            with open(libdata["path"]+'/lib/cache/currentuser.temp', 'r') as file:
                return({"exit": "success", "data": json.load(file)})
                file.close()
        except:
            return(debug.error.returne("1"))  # Renvoie une erreur s'il y a un problème lors de la récupération des données

# Classe pour gérer les opérations de connexion
class login():
    def card(id: str):
        try:
            # Vérifie si l'identifiant de carte existe dans la base de données et configure l'utilisateur actuel en conséquence
            if not lib.db.users.find("cardid", id)["exit"] == "error":
                currentuser.set(lib.db.users.find("cardid", id)["data"])
                return({"exit": "sucsses", "data": "null"})
            else:
                currentuser.set({"name": "null", "uuid": 0, "cardid": 0, "mail": "null"})
                return(debug.error.returne("3"))  # Renvoie une erreur si l'identifiant de carte n'est pas trouvé
        except:
            return(debug.error.returne("5"))  # Renvoie une erreur s'il y a un problème lors du processus de connexion

    def uuid(uuid: str):
        try:
            # Vérifie si l'UUID existe dans la base de données et configure l'utilisateur actuel en conséquence
            if not lib.db.users.find("uuid", uuid)["exit"] == "error":
                currentuser.set(lib.db.users.find("uuid", uuid))
                return({"exit": "sucsses", "data": "null"})
            else:
                currentuser.set({"name": "null", "uuid": 0, "cardid": 0, "mail": "null"})
                return(debug.error.returne("3"))  # Renvoie une erreur si l'UUID n'est pas trouvé
        except:
            return(debug.error.returne("5"))  # Renvoie une erreur s'il y a un problème lors du processus de connexion

# Classe pour gérer les opérations de déconnexion
class logout():
    def current():
        try:
            # Déconnexion de l'utilisateur actuel
            currentuser.set({"name": "null", "uuid": 000, "cardid": 000, "mail": "null"})
            return({"exit": "sucsses", "data": "null"})
        except:
            return(debug.error.returne("6"))  # Renvoie une erreur s'il y a un problème lors du processus de déconnexion

# Classe pour gérer la création d'utilisateurs
class manager():
    def add(name: str, cardid: str, mail: str):
        # Vérifie si le nom, l'identifiant de carte et l'adresse e-mail sont uniques dans la base de données
        if not lib.db.users.find("name", name)["exit"] == "error":
            return(debug.error.returne("14"))  # Renvoie une erreur si le nom existe déjà
        elif not lib.db.users.find("cardid", cardid)["exit"] == "error":
            return(debug.error.returne("15"))  # Renvoie une erreur si l'identifiant de carte existe déjà
        elif not lib.db.users.find("mail", mail)["exit"] == "error":
            return(debug.error.returne("16"))  # Renvoie une erreur si l'adresse e-mail existe déjà
        elif lib.db.users.find("name", name)["exit"] == "error" and lib.db.users.find("cardid", cardid)["exit"] == "error" and lib.db.users.find("mail", mail)["exit"] == "error":
            try:
                # Ajoute un nouvel utilisateur à la base de données
                lib.db.users.add(name, cardid, mail)
                return {"exit": "sucsses"}  # Renvoie un succès si l'ajout est effectué avec succès
            except:
                return(debug.error.returne("13"))  # Renvoie une erreur s'il y a un problème lors de l'ajout d'un utilisateur
