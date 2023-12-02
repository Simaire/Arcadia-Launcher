from fastapi import FastAPI
from enum import Enum
import json
import os
import sys
 
with open(os.path.join(os.path.dirname(__file__), 'cache/apidata.temp'), 'r') as file:
    apidata = json.load(file)
    file.close()

sys.path.append(apidata["path"])

import lib.user as user
import lib.data as data
import lib.game as game
import lib.db as db
import lib.debug as debug

app = FastAPI()

class dbtype(str, Enum):
    name = "name"
    uuid = "uuid"
    cardid = "cardid"
    mail = "mail"
    insdate ="instade"

class logintype(str, Enum):
    card = "card"
    uuid = "uuid"

class edittype(str, Enum):
    name = "name"
    mail = "mail"
    cardid = "cardid"

class lib(str, Enum):
    db = "db"
    debug= "debug"
    game = "game"
    rsa = "rsa"
    save = "save"
    tools = "tools"
    user = "user"


@app.get("/")
async def root():
    return {"error": "404"}

@app.get("/user/curent")
async def curent_user():
    return user.currentuser.get()

@app.get("/user/find/{type}")
async def find_user(type: dbtype, data: str):
    return(db.users.find(type,data))

@app.put("/user/login/{type}")
async def login_user(type: logintype, data: str):
    if type is logintype.card:
        return(user.login.card(data))
    if type is logintype.uuid:
        return (user.login.uuid(data))

@app.put("/user/logout")
async def logout_user():
    return (user.logout.current())

@app.post("/user/register")
async def register_user(name: str,cardid: str,mail: str):
    return(user.manager.add(name,cardid,mail))

@app.delete("/user/remove")
async def remove_user(uuid: str):
    return (db.users.remove(uuid))

@app.put("/user/edit")
async def edit_user(uuid: str,type: edittype, data: str):
    return(db.users.edit(uuid,type,data))

@app.get("/game/curent")
async def curent_game():
    return(game.currentgame.get())

@app.put("/game/clear")
async def clear_game():
    return(game.clear())

@app.put("/game/load")
async def load_game(name:str):
    return (game.load(name))

@app.get("/game/launch")
async def launch_game():
    return (game.launch())

@app.put("/game/close")
async def close_game():
    return (game.close())

@app.get("/game/liste")
async def liste_game():
    return (data.game.liste())

@app.put("/save/save")
async def save_save():
    return data.save.save(game.curentgame["name"])

@app.get("/save/load")
async def load_save():
    try:
        data.save.load(game.curentgame["name"])
        return {"exit": "success"}
    except:
        return {"exit": "error"}

@app.get("/debug/libversion")
async def libversion_debug(lib: lib):
    return {"exit": debug.version.lib(lib)}

@app.get("/debug/apitest")
async def apitest_debug():
    return debug.test.apitest()