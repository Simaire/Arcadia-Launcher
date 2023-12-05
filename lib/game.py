#game.py by Simaire v-1.0.0
debug = {"programe":"game.py", "version": "1", "author": "Simaire"}   #information du fichier


import os
import sys
import json
import shutil

with open(os.path.join(os.path.dirname(__file__), 'cache/libdata.temp'), 'r') as file:  #Ouverture du fichier libdata.temp
    libdata = json.load(file)
    file.close()

sys.path.append(libdata["path"])
import lib.debug as debug
import lib.data as data

curentgame = {"name": "null","uuid": 000}
class currentgame():
    if os.path.exists(libdata["path"]+'/lib/cache/') == False:
        os.mkdir(libdata["path"]+"/lib/cache/")

    def set(data: json):
        with open(libdata["path"]+'/lib/cache/currentgame.temp', 'w') as file:
            json.dump(data, file, sort_keys=True, indent=4)
            file.close()
    def get():
        try:
            with open(libdata["path"]+'/lib/cache/currentgame.temp', 'r') as file:
                return({"exit": "success", "data":json.load(file)})
                file.close()
        except:
            return(debug.error.returne("9"))

def clear():
        currentgame.set({"name": "null","uuid": 000})
        shutil.rmtree(libdata["path"] + "/game/curent/")
        os.mkdir(libdata["path"] + "/game/curent/")
        return({"exit": "sucsses", "data": "null"})

def load(name: str):
    clear()
    try:
        
        data.game.read(name)
        
        cg = currentgame.get()
        cg["name"] = name
        currentgame.set(cg)
        return({"exit": "sucsses", "data": "null"})
    except:
           return(debug.error.returne("10"))

def launch():
    try:
        import game.curent.index
        game.curent.lunch.start()
        return({"exit": "sucsses", "data": "null"})
    except:
         return(debug.error.returne("11"))
    
def info():
    try:
        import game.curent.info
        game.curent.lunch.start()
        return({"exit": "sucsses", "data": "null"})
    except:
         return(debug.error.returne("11"))

def close():
    try:
        import game.curent.lunch
        game.curent.lunch.stop()
        return({"exit": "sucsses", "data": "null"})
    except:
         return(debug.error.returne("12"))
