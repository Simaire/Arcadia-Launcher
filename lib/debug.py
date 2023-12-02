#debug.py by Simaire v-1.0.0
debug = {"programe":"debug.py", "version": "1", "author": "Simaire"}   #information du fichier

import json
import os
import sys

with open(os.path.join(os.path.dirname(__file__), 'cache/libdata.temp'), 'r') as file:
    libdata = json.load(file)
    file.close()
sys.path.append(libdata["path"])
import lib.db as db
import lib.game as game
import lib.tools as tools
import lib.user as user
import lib.data as data

class error:
    def returne(code: str):
        with open(libdata["path"]+'/data/system/error.json', 'r') as file:
            error = json.load(file)
        file.close()
        
        try:
            return({"exit": "error", "code": code, "error": error[code]})
        except:
            return({"exit": "error", "code": code, "error": error["0"]})

class version:
    def arcadia():
        return("jsp")
    
    def lib(lib:str):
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
            return(error.returne("4"))

class test:
    def apitest():
        return {"exit": "sucsses"}