#terminal.py by Simaire v-1.0.0
debug = {"programe":"terminal.py", "version": "1", "author": "Simaire"} #information du fichier

import os
import sys
import json

with open(os.path.join(os.path.dirname(__file__), 'cache/tooldata.temp'), 'r') as file:  #Ouverture du fichier tooldata.temp
    tooldata = json.load(file)
    file.close()

sys.path.append(tooldata["path"])
import lib.db

def cmd(cmd):
    if cmd == "help":
        print(
            "lib."
        )
    else:
        try:
            exec("print("+cmd+")")
        except:
            print("commande invalid, esser help") 

cmd1 = ""
while not cmd1 == "stop":
    cmd1 = input("arcadia: ")
    cmd(cmd1)    
        