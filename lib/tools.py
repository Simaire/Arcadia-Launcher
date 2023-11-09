#tools.py by Simaire v-1.0.0
debug = {"programe":"tools.py", "version": "1", "author": "Simaire"}   #information du fichier

import os
import uuid
import datetime


class binary():
    def write(data: str, path: str):
        with open(path, "wb") as f:
            f.write(data)
        f.close()

    def read(path: str):
        with open(path, "rb") as f:
            data = f.read()
        f.close()
        return(data)

class other():
    def uuid(data: str):
        return(str(uuid.uuid5(uuid.uuid4(), data)))
    
    def date():
        return(str(datetime.date.today()))
    