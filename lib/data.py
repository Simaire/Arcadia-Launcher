debug = {"programe":"data.py", "version": "1", "author": "Simaire"}   #information du fichier

import os   #import des library
import json
import sys
import shutil
from Crypto.PublicKey import RSA
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Random import get_random_bytes


with open(os.path.join(os.path.dirname(__file__), 'cache/libdata.temp'), 'r') as file:  #Ouverture du fichier libdata.temp
    libdata = json.load(file)   #Recuperation des donnée
    file.close()    #Fermeture du fichier libdata.temp

sys.path.append(libdata["path"])

data = libdata["path"]+"/data/"

class rsa():
    def chiffre(data, path:str, key:str, encod:bool):
        session_key = get_random_bytes(16)
        cipher_aes = AES.new(session_key, AES.MODE_EAX)
        if encod is True:
            data = data.encode("utf-8")
            
        ciphertext, tag = cipher_aes.encrypt_and_digest(data)
    
        with open(path, "wb") as out:
            [ out.write(x) for x in (PKCS1_OAEP.new(RSA.import_key(open(key).read())).encrypt(session_key), cipher_aes.nonce, tag, ciphertext) ]
        out.close()

    def read(path:str,key:str, encod:bool):
    
        file_in = open(path, "rb")
        enc_session_key, nonce, tag, ciphertext = \
            [ file_in.read(x) for x in (RSA.import_key(open(key).read()).size_in_bytes(), 16, 16, -1) ]
        file_in.close()

        data = AES.new(PKCS1_OAEP.new(RSA.import_key(open(key).read())).decrypt(enc_session_key), AES.MODE_EAX, nonce).decrypt_and_verify(ciphertext, tag)
        if encod is True:
            data = data.decode("utf-8")
        return(data)

class tool():
    def write(data: str, path: str, byte:bool=False):
        if byte == True:
            with open(path, "wb") as f:
                f.write(data)
            f.close()
        else:
            with open(path, "w") as f:
                f.write(data)
            f.close() 

    def read(path: str, byte:bool=False):
        if byte == True:
            with open(path, "rb") as f:
                data = f.read()
            f.close()
        else:
            with open(path, "r") as f:
                data = f.read()
            f.close()
        return(data)

class game():
    global game_file
    game_file = data+"/game/"
    def read(name:str):
        gamein = game_file + name +".agf"
        gameout = libdata["path"] + "/game/curent/index.py"
        key = data + "/key/game.pem"
        tool.write(rsa.read(gamein,key,False), gameout,True)
    def liste():
        try:
            return {"exit": "success", "data": [ f.split(".")[0] for f in [ f for f in os.listdir(game_file) if os.path.isfile(os.path.join(game_file,f)) ] if f.split('.')[-1] == "agf"]}
        except:
            return {"exit": "error", "data": "null"}

class temp():
    global temp_file, temp_pubkey
    temp_file = data+"system/temp/"
    temp_pubkey = data+"/key/pub_temp.pem"
    
    def new(name:str, data:str, secure:bool=False):
        if secure == True:
            rsa.chiffre(data,temp_file+name+".atf",temp_pubkey, True)
        else:
            tool.write(data,temp_file+name+".atf")
    
    def read(name:str, data:str, secure:bool=False):
        if secure == True:
            return(rsa.read(temp_file+name+".atf",temp_pubkey, True))
        else:
            return(tool.read(temp_file+name+".atf"))
 
class save():
    global save_pubkey,game_file,save_temp,save_privekey
    save_pubkey = libdata["path"]+"/data/key/pub_save.pem"
    game_file = libdata["path"]+"/game/curent/File/save"
    save_temp = data+"system/temp/tempsave"
    save_privekey = libdata["path"]+"/data/key/prive_save.pem"
    
    def save(game):

        save_file = libdata["path"]+"/data/save/"+game+".asf"
        shutil.make_archive(save_temp,"tar",root_dir=game_file)
        rsa.chiffre(tool.read(save_temp+".tar", True),save_file,save_pubkey,False)
        os.remove(save_temp+".tar")
        
    def load(save:str):
        save_file = libdata["path"]+"/data/save/"+save+".asf"
        
        tool.write(rsa.read(save_file, save_privekey, False), game_file+".tar", True)
        if os.path.exists(game_file) == True:
            shutil.rmtree(game_file)
        shutil.unpack_archive(game_file+".tar", game_file, "tar")
        os.remove(game_file+".tar")
        
        

#temp.new("test","cc")
#game.read("game_exemple")
#print(game.liste())
#save.load("test")
print(game.liste())