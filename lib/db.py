#db.py by Simaire v-1.0.0
debug = {"programe":"db.py", "version": "1", "author": "Simaire"}   #information du fichier

import os   #import des library
import json
import sqlite3
import uuid
import datetime
import sys

with open(os.path.join(os.path.dirname(__file__), 'cache/libdata.temp'), 'r') as file:  #Ouverture du fichier libdata.temp
    libdata = json.load(file)   #Recuperation des donnée
    file.close()    #Fermeture du fichier libdata.temp

sys.path.append(libdata["path"])
import lib.tools as tools
import lib.debug as debug


def open(path): #Charger la base de donner
    global con  #Variable utiliser pour interagire avec les bd
    global cur

    con = sqlite3.connect(os.path.join(libdata["path"],path))
    cur = con.cursor()
def close():    #Fermer la db ouverte actuellement
    try:    #Tentative de fermeture
        cur.close()
        con.close()
    except: #Si il n'y en a pas d'ouverte
        pass

class users():  #Coresspond a la bd utilisateur
    global con,cur
    close() #Fermer la base de donner deja ouverte
    open("data/db/users.db")   #Ouvrire la bonne bd
    
    #if cur.execute("SELECT name FROM sqlite_master").fetchone() is None or not "users" in cur.execute("SELECT name FROM sqlite_master").fetchone(): #Verifier si la bd existe
    #    cur.execute("CREATE TABLE users(name, uuid, cardid, mail, insdate)")     #Crée la table utilisateur (si elle nexiste pas)
    cur.execute("CREATE TABLE IF NOT EXISTS users(name, uuid, cardid, mail, insdate)")

    def add(name,cardid,mail):    #Ajouter des donner dans la db (aucune verif)
        global con,cur
        uuid = tools.other.uuid(name)
        insdate = tools.other.date()
    
        cur.execute("INSERT INTO users VALUES(?, ?, ?, ?, ?)", (name, uuid, cardid, mail, insdate),) #Ajout a la db
        con.commit()    #Confirmation
    
    def find(type, data):   #Recuperé les information
        global con,cur
        dbdata=""
        if type == "name":  #Rechercher a partire du nom
            dbdata =  cur.execute("SELECT name, uuid, cardid, mail, insdate FROM users WHERE name = ?",(data,),).fetchall()
            if not len(dbdata) == 0:
                return({"exit": "success", "data": dbdata})  #Requette a la db
            else:
                return(debug.error.returne("3"))
        elif type == "uuid":    #Rechercher a partire de l'uuid
            dbdata = cur.execute("SELECT name, uuid, cardid, mail, insdate FROM users WHERE uuid = ?",(data,),).fetchall()
            if not len(dbdata) == 0:
                return({"exit": "success", "data": dbdata})  #Requette a la db
            else:
                return(debug.error.returne("3"))
        elif type == "cardid":  #Rechercher a partire de cardid
            dbdata = cur.execute("SELECT name, uuid, cardid, mail, insdate FROM users WHERE cardid = ?",(data,),).fetchall()
            if not len(dbdata) == 0:
                return({"exit": "success", "data": dbdata})  #Requette a la db
            else:
                return(debug.error.returne("3"))
        elif type == "mail":    #Rechercher a partire du mail
            data = cur.execute("SELECT name, uuid, cardid, mail, insdate FROM users WHERE mail = ?",(data,),).fetchall()
            if not len(dbdata) == 0:
                return({"exit": "success", "data": data})  #Requette a la db
            else:
                return(debug.error.returne("3"))
        elif type == "insdate": #Rechercher a partire de la date de creation
            data = cur.execute("SELECT name, uuid, cardid, mail, insdate FROM users WHERE insdate = ?",(data,),).fetchall()
            if not len(dbdata) == 0:
                return({"exit": "success", "data": data})  #Requette a la db
            else:
                return(debug.error.returne("3"))
        else:   #en cas de type invalid
            return(debug.error.returne("2"))

        
    def edit(uuid: str, type: str, data: str):   #Modifier les donner de l'utilisateur a partire de uuid
        global con,cur
        try:
            if type == "name":  #Changer le nom
                cur.execute("UPDATE users SET name = ? WHERE uuid = ?",(data, uuid),)   #Requette a la db
                con.commit()
                return({"exit": "sucsses", "data": "null"})
            elif type == "mail":    #Changer le mail
                cur.execute("UPDATE users SET mail = ? WHERE uuid = ?",(data, uuid),)   #Requette a la db
                con.commit()
                return({"exit": "sucsses", "data": "null"})
            elif type == "cardid":  #Changer la carte
                cur.execute("UPDATE users SET cardid = ? WHERE uuid = ?",(data, uuid),) #Requette a la db
                con.commit()
                return({"exit": "sucsses", "data": "null"})
        except:
            return(debug.error.returne("8"))

    def remove(uuid: str):   #Suprimer un ellement de la db, Uniquement a partire de uuid (pour eviter toute erreur)
        global con,cur
        if not users.find("uuid", uuid)["exit"] == "error":
            cur.execute("DELETE FROM users WHERE uuid=?",(uuid,),)  #Supresion de lelement
            con.commit()
            return({"exit": "sucsses", "data": "null"})
        else:
            return(debug.error.returne("7"))

'''class game():
    close()
    open("data/db/game.db")
    
    if cur.execute("SELECT name FROM sqlite_master").fetchone() is None or not "game" in cur.execute("SELECT name FROM sqlite_master").fetchone(): #Crée la table utilisateur (si elle nexiste pas)
        cur.execute("CREATE TABLE game(name, uuid, path, insdate)")
    
    
    def add(name,path):    #Ajouter des donner dans la db (aucune verif)
        uid = str(uuid.uuid5(uuid.uuid4(), name))   #Genere un uuid
        insdate = str(datetime.date.today())    #Recupere la date

        cur.execute("INSERT INTO game VALUES(?, ?, ?, ?)", (name, uid, path, insdate),) #Ajout a la db
        con.commit()    #Confirmation

    def find(type, data):   #Recuperé les information
        if type == "name":  #Rechercher a partire du nom
            return(cur.execute("SELECT name, uuid, path, insdate FROM game WHERE name = ?",(data,),).fetchall())   #Requette a la db
        elif type == "uuid":    #Rechercher a partire de l'uuid
            return(cur.execute("SELECT name, uuid, path, insdate FROM game WHERE uuid = ?",(data,),).fetchall())   #Requette a la db
        elif type == "path":    #Rechercher a partire du chemin
            return(cur.execute("SELECT name, uuid, path, insdate FROM game WHERE path = ?",(data,),).fetchall())   #Requette a la db
        elif type == "insdate": #Rechercher a partire de la date de creation
            return(cur.execute("SELECT name, uuid, path, insdate FROM game WHERE insdate = ?",(data,),).fetchall())    #Requette a la db
        else:   #en cas de type invalid
            return("error")
        
    def remove(uuid):
        cur.execute("DELETE FROM game WHERE uuid=?",(uuid,),)
        con.commit
        

'''