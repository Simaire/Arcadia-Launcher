#user.py by Simaire v-1.0.0
debug = {"programe":"user.py", "version": "1", "author": "Simaire"}

import json
import os
import sys

with open(os.path.join(os.path.dirname(__file__), 'cache/libdata.temp'), 'r') as file:
    libdata = json.load(file)
    file.close()
sys.path.append(libdata["path"])
import lib.db
import lib.debug as debug

class currentuser():
    if os.path.exists(libdata["path"]+'/lib/cache/') == False:
        os.mkdir(libdata["path"]+"/lib/cache/")

    def set(data: json):
        with open(libdata["path"]+'/lib/cache/currentuser.temp', 'w') as file:
            json.dump(data, file, sort_keys=True, indent=4)
            file.close()
    def get():
        try:
            with open(libdata["path"]+'/lib/cache/currentuser.temp', 'r') as file:
                return({"exit": "success", "data": json.load(file)})
                file.close()
        except:
            return(debug.error.returne("1"))
        

class login():
    def card(id: str):
        try:
            if not lib.db.users.find("cardid",id)["exit"] == "error":
                currentuser.set(lib.db.users.find("cardid",id)["data"])
                return({"exit": "sucsses","data": "null"})
            else:
                currentuser.set({"name": "null","uuid": 0, "cardid": 0, "mail": "null"})
                return(debug.error.returne("3"))
        except:
            return(debug.error.returne("5"))

    def uuid(uuid: str):
        try:
            if not lib.db.users.find("uuid",uuid)["exit"] == "error":
                currentuser.set(lib.db.users.find("uuid",uuid))
                return({"exit": "sucsses","data": "null"})
            else:
                currentuser.set({"name": "null","uuid": 0, "cardid": 0, "mail": "null"})
                return(debug.error.returne("3"))
        except:
            return(debug.error.returne("5"))

class logout():
    def current():
        try:
            currentuser.set({"name": "null","uuid": 000, "cardid": 000, "mail": "null"})
            return({"exit": "sucsses", "data": "null"})
        except:
            return(debug.error.returne("6"))

class manager():
    def add(name: str,cardid: str,mail: str):
        if not lib.db.users.find("name",name)["exit"] == "error":
            return(debug.error.returne("14"))
        elif not lib.db.users.find("cardid",cardid)["exit"] == "error":
            return(debug.error.returne("15"))
        elif not lib.db.users.find("mail",mail)["exit"] == "error":
            return(debug.error.returne("16"))
        elif lib.db.users.find("name",name)["exit"] == "error" and lib.db.users.find("cardid",cardid)["exit"] == "error" and lib.db.users.find("mail",mail)["exit"] == "error":
            try:
                lib.db.users.add(name,cardid,mail)
                return {"exit": "sucsses"}
            except:
                return(debug.error.returne("13"))
