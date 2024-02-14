#main.py by Simaire v-1.0.0
debug = {"programe":"main.py", "version": "1", "author": "Simaire"} #information du fichier

import os   #import des library
import json



#Creation des fichier .temp (utile pour definire leur emplacement)
libdata = {"path": os.path.dirname(__file__)}   #Création dun dictio partager entre toute les library
if os.path.exists('lib/cache/') == False:
    os.mkdir("lib/cache/")
with open(os.path.join(os.path.dirname(__file__), 'lib/cache/libdata.temp'), 'w') as file:  #Création du fichier libdata.temp
    json.dump(libdata, file, sort_keys=True, indent=4)
    file.close()

tooldata = {"path": os.path.dirname(__file__)}   #Création dun dictio partager entre tout les outils
if os.path.exists('tool/cache/') == False:
    os.mkdir("tool/cache/")
with open(os.path.join(os.path.dirname(__file__), 'tool/cache/tooldata.temp'), 'w') as file:  #Création du fichier toolsdata.temp
    json.dump(tooldata, file, sort_keys=True, indent=4)
    file.close()

uidata = {"path": os.path.dirname(__file__)}   #Création dun dictio partager entre tout les ui
if os.path.exists('ui/cache/') == False:
    os.mkdir("ui/cache/")
with open(os.path.join(os.path.dirname(__file__), 'ui/cache/uidata.temp'), 'w') as file:  #Création du fichier toolsdata.temp
    json.dump(uidata, file, sort_keys=True, indent=4)
    file.close()

apiata = {"path": os.path.dirname(__file__)}   #Création dun dictio partager entre tout les ui
if os.path.exists('api/cache/') == False:
    os.mkdir("api/cache/")
with open(os.path.join(os.path.dirname(__file__), 'api/cache/apidata.temp'), 'w') as file:  #Création du fichier toolsdata.temp
    json.dump(uidata, file, sort_keys=True, indent=4)
    file.close()

#import des lib custom
#import lib.game as game
#import lib.user as user
#import lib.db as db
#import lib.debug as debug
#import lib.data as data

#game.clear()
#game.load("game_exemple")
#game.lunch()
#save.load(game.curent())
#user.manager.add("bob","9696","bobo@mail")
#print(db.game.find("name", "bob"))
#print(db.users.edit("9999","name","charle"))
#print(debug.error.returne("1"))
#RSA.newkey("/data/")
#data.temp.new("test", "coucou")

#RSA.chiffre("test","test.bin", "data\key\pub_temp.pem")
    #une modif comme une autre