#game.py by Simaire v-1.0.0
debug = {"programe":"game.py", "version": "1", "author": "Simaire"}   # Informations du fichier

import os
import sys
import json
import shutil

# Chargement des données de bibliothèque depuis un fichier JSON
with open(os.path.join(os.path.dirname(__file__), 'cache/libdata.temp'), 'r') as file:
    libdata = json.load(file)  # Chargement des données JSON
    file.close()

sys.path.append(libdata["path"])  # Ajout du chemin au chemin système pour permettre l'importation de modules depuis ce chemin

# Importation de modules personnalisés depuis les bibliothèques
import lib.debug as debug
import lib.data as data

# Initialisation des variables de jeu actuel
curentgame = {"name": "null","uuid": 000}

# Classe pour gérer le jeu actuel
class currentgame():
    # Vérification et création du répertoire de cache s'il n'existe pas
    if os.path.exists(libdata["path"]+'/lib/cache/') == False:
        os.mkdir(libdata["path"]+"/lib/cache/")

    def set(data: json):
        # Écriture des données du jeu actuel dans un fichier temporaire JSON
        with open(libdata["path"]+'/lib/cache/currentgame.temp', 'w') as file:
            json.dump(data, file, sort_keys=True, indent=4)
            file.close()

    def get():
        try:
            # Récupération des données du jeu actuel depuis le fichier temporaire JSON
            with open(libdata["path"]+'/lib/cache/currentgame.temp', 'r') as file:
                return({"exit": "success", "data":json.load(file)})
                file.close()
        except:
            return(debug.error.returne("9"))  # Renvoie une erreur s'il y a un problème lors de la récupération des données

# Fonction pour effacer les données du jeu actuel
def clear():
    currentgame.set({"name": "null","uuid": 000})
    shutil.rmtree(libdata["path"] + "/game/curent/")  # Suppression du répertoire du jeu actuel
    os.mkdir(libdata["path"] + "/game/curent/")  # Création d'un nouveau répertoire pour le jeu actuel
    return({"exit": "sucsses", "data": "null"})

# Fonction pour charger un jeu spécifique
def load(name: str):
    clear()  # Efface les données du jeu actuel
    try:
        data.game.read(name)  # Lecture des données du jeu spécifié
        cg = currentgame.get()  # Récupération des données actuelles du jeu
        cg["name"] = name  # Mise à jour du nom du jeu
        currentgame.set(cg)  # Enregistrement des données du jeu actuel
        return({"exit": "sucsses", "data": "null"})
    except:
        return(debug.error.returne("10"))  # Renvoie une erreur s'il y a un problème lors du chargement du jeu

# Fonction pour lancer le jeu
def launch():
    try:
        import game.curent.index  # Importation du module d'index du jeu
        game.curent.lunch.start()  # Démarrage du jeu
        return({"exit": "sucsses", "data": "null"})
    except:
        return(debug.error.returne("11"))  # Renvoie une erreur s'il y a un problème lors du lancement du jeu

# Fonction pour obtenir des informations sur le jeu en cours
def info():
    try:
        import game.curent.info  # Importation du module d'informations sur le jeu
        game.curent.lunch.start()  # Obtention d'informations sur le jeu
        return({"exit": "sucsses", "data": "null"})
    except:
        return(debug.error.returne("11"))  # Renvoie une erreur s'il y a un problème lors de la récupération des informations sur le jeu

# Fonction pour fermer le jeu
def close():
    try:
        import game.curent.lunch  # Importation du module de fermeture du jeu
        game.curent.lunch.stop()  # Arrêt du jeu
        return({"exit": "sucsses", "data": "null"})
    except:
        return(debug.error.returne("12"))  # Renvoie une erreur s'il y a un problème lors de la fermeture du jeu
