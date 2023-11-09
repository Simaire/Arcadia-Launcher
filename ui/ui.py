import pygame
import os
import sys
import json
import requests
import time

with open(os.path.join(os.path.dirname(__file__), 'cache/uidata.temp'), 'r') as file:
    uidata = json.load(file)
    file.close()
sys.path.append(uidata["path"])


pygame.init()
asset = uidata["path"]+"/ui/asset"
pygame.display.set_caption("Arcadia",asset+"/logo.ico")
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
clock = pygame.time.Clock()
currentwindows = 0

login_bg = pygame.image.load(asset+"/login_bg.png")
register_bg = pygame.image.load(asset+"/register_bg.png")
game_bg = pygame.image.load(asset+"/game_bg.png")

running = True
api = False
refresh = 5

while not api == True: #test api
    try:
        if requests.get("http://127.0.0.1:8000/debug/apitest").json()["exit"] == "sucsses":
            print("api disponible")
            api = True
    except:
        print("Api indisponible")
        time.sleep(refresh)
#initialisation
requests.put("http://127.0.0.1:8000/user/logout")
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
    
    if currentwindows == 0: #aceuille
        screen.blit(login_bg, (0, 0))
        pygame.display.flip()
       
        requet = requests.get("http://127.0.0.1:8000/user/curent").json()

        if requet["exit"] == "success" and not requet["data"]["uuid"] == 0 and not requet["data"]["uuid"] == 1:
            print("yolo")
            currentwindows = 2 #Game page
        elif requet["exit"] == "success" and requet["data"]["uuid"] == 1:
            currentwindows = 1 #Registration    
        else:
            time.sleep(refresh)
    
    if currentwindows == 1: #registration
        screen.blit(register_bg, (0, 0))
        pygame.display.flip()
    
    if currentwindows == 2: #gamme selection
        screen.blit(game_bg, (0, 0))
        pygame.display.flip()





    clock.tick(60)