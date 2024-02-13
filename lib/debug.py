#debug.py by Simaire v-1.0.0
debug = {"programe":"debug.py", "version": "1", "author": "Simaire"}   # Informations du fichier

import json
import os
import sys

# Chargement des données de bibliothèque depuis un fichier JSON
with open(os.path.join(os.path.dirname(__file__), 'cache/libdata.temp'), 'r') as file:
    libdata = json.load(file)  # Chargement des données JSON
    file.close()
sys.path.append(libdata["path"])  # Ajout du chemin au chemin système pour permettre l'importation de modules depuis ce chemin

# Importation des modules personnalisés depuis les bibliothèques
import lib.db as db
import lib.game as game
import lib.tools as tools
import lib.user as user
import lib.data as data

# Classe pour gérer les erreurs
class error:
    def returne(code: str):
        # Chargement des erreurs depuis le fichier JSON spécifié dans les données de bibliothèque
        with open(libdata["path"]+'/data/system/error.json', 'r') as file:
            error = json.load(file)  # Chargement des erreurs depuis le fichier JSON
        file.close()
        
        try:
            # Tentative de récupération de l'erreur correspondant au code fourni
            return({"exit": "error", "code": code, "error": error[code]})  # Renvoie l'erreur correspondant au code
        except:
            # Si l'erreur n'est pas trouvée, renvoie une erreur par défaut avec le code "0"
            return({"exit": "error", "code": code, "error": error["0"]})

# Classe pour gérer les versions
class version:
    def arcadia():
        return("jsp")  # Retourne une chaîne statique ("jsp" dans ce cas)

    def lib(lib:str):
        # Retourne la version d'une bibliothèque spécifique si elle est présente dans les données de débogage
        if lib == "db":
            return(db.debug["version"])
        elif lib == "debug":
            return(debug["version"])
        elif lib == "data":
            return(data.debug["version"])
        elif lib == "game":
            return(game.debug["version"])
        elif lib == "tools":
            return(tools.debug["version"])
        elif lib == "user":
            return(user.debug["version"])
        else:
            return(error.returne("4"))  # Renvoie une erreur si la bibliothèque demandée n'est pas trouvée

# Classe pour les tests
class test:
    def apitest():
        return {"exit": "sucsses"}  # Retourne un dictionnaire indiquant le succès du test
