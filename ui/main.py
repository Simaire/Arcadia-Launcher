'''
Script Main gérant le déroulement du programme Arcadia au Front End. 
Responsable d'appeler les pages et de faire les interactions avec le Back End.

Script par Ethan Rollet

'''

#import des librairies
import pygame
import sys
import time
import threading
import requests
import json

#import des autre scripts si besoin
#from Dossier import Fichier


class FenetrePrincipale:#creation de la classe qui correspond a la fenetre ouvert sur l'ordinateur
    def __init__(self, param):
        #importation des parametres de la fenetre et initialisation de celle ci
        self.param = param
        pygame.init()
        self.fenetre = pygame.display.set_mode((param['largeur'], param['hauteur'])#,pygame.FULLself.fenetre
        )
        pygame.display.set_caption("Ma fenêtre principale")
        self.stop=False
        self.contenu = 0
        self.overlay = 0
        self.clavierAZERTY = [
                ["a", "z", "e", "r", "t", "y", "u", "i", "o", "p"],
                ["q", "s", "d", "f", "g", "h", "j", "k", "l", "m"],
                ["w", "x", "c", "v", "b", "n","-","_", "@", "."]
            ]
        self.caracteresSPECIAUX = []
        self.demarrer_thread() #demarrage du thread et ouverture de la fenetre
         
    def mettre_a_jour(self):#actualisation
        pygame.display.update()

    def run(self): #fonction de mise a jour de la fenetre lancée sur un nouveau Thread
        while not self.stop:
            
            self.afficher_contenu() # on choisis quel type de fenetre c'est
            self.mettre_a_jour() # on affiche

    def demarrer_thread(self):# Crée et démarre le thread
        self.thread = threading.Thread(target=self.run)
        self.thread.start()

    def arreter_thread(self):#ferme la fentre et arrete le thread
        self.stop = True
        self.thread.join()
    
    def afficher_contenu(self): #selectionne quel contenu afficher en fonction du numéro dans la variable self.contenu
        if self.contenu == 0:
            self.afficher_rien()
        elif self.contenu == 1:
            self.afficher_croix()
        elif self.contenu == 2:
            self.afficher_veille()
        elif self.contenu == 3:
            self.afficher_clavier()
        elif self.contenu == 4:
            self.afficher_selecteur()
        if self.overlay == 1 :
            self.afficher_deco()
    
    def afficher_croix(self): #scipt d'une page
        self.contenu = 1 #numéro associé
        surface = self.fenetre #definition de l'environnement

        #script, ici une croix rouge
        rouge = (255, 0, 0)  
        largeur_ligne = 40  
        pygame.draw.rect(surface, rouge, (400, 100, 340, largeur_ligne))

    def afficher_deco(self): #script d'un overlay
        self.overlay = 1 #numéro associé
        surface = self.fenetre #definition de l'environnement

        #script, ici une croix rouge
        bleu = (66, 135, 245)  
        largeur_ligne = 70  
        pygame.draw.rect(surface, bleu, (300, 200, 500, largeur_ligne))
    
    def afficher_clavier(self):
        self.contenu=3
        global index
        WHITE = (255, 255, 255)
        BLACK = (0, 0, 0)
        GRAY = (200, 200, 200)
        YELLOW = (255, 255, 0)

        # Dimensions de la fenêtre

        # Dimensions des boutons
        BUTTON_WIDTH = 50
        BUTTON_HEIGHT = 50
        BUTTON_SPACING = 10
        SHIFT_BUTTON_HEIGHT = BUTTON_HEIGHT * 3 + BUTTON_SPACING * 2
        SHIFT_BUTTON_WIDTH = BUTTON_WIDTH + 20
        def draw_button(text, rect, color):
            pygame.draw.rect(self.fenetre, color, rect)
            text_surface = font.render(text, True, BLACK)
            text_rect = text_surface.get_rect(center=(rect[0] + rect[2] // 2, rect[1] + rect[3] // 2))
            self.fenetre.blit(text_surface, text_rect)


        def draw_text_box(x, y, width, height, color):
            pygame.draw.rect(self.fenetre, color, (x, y, width, height), 2)

        def main():
            

            
            

            shift_active = False

            
            shift_button_rect = (10, (self.param['hauteur'] - SHIFT_BUTTON_HEIGHT) // 2 - 5, SHIFT_BUTTON_WIDTH, SHIFT_BUTTON_HEIGHT)
            shift_text = "Shift"
            shift_button = (shift_text, shift_button_rect)
            buttons = []
            buttons.append(shift_button)
            fenetre_principale.caracteresSPECIAUX.append(shift_button)

            for k in range(len(self.clavierAZERTY)):
                for i in range(len(self.clavierAZERTY[k])):
                    x = i * (BUTTON_WIDTH + BUTTON_SPACING) + SHIFT_BUTTON_WIDTH + 20
                    y = k * (BUTTON_HEIGHT + BUTTON_SPACING) + (self.param['hauteur'] - (len(self.clavierAZERTY) * (BUTTON_HEIGHT + BUTTON_SPACING))) // 2
                    rect = (x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
                    button_text = self.clavierAZERTY[k][i].upper() if shift_active else self.clavierAZERTY[k][i]
                    button = (button_text, rect)
                    buttons.append(button)


            # Symbole ←
            backspace_symbol = "↤"
            backspace_rect = (self.param['largeur'] - 110, (self.param['hauteur'] - 180) // 2, 90, 50)
            buttons.append((backspace_symbol, backspace_rect))
            fenetre_principale.caracteresSPECIAUX.append((backspace_symbol, backspace_rect))

            enter_symbol = "↲"
            enter_rect = (self.param['largeur'] - 110, (self.param['hauteur'] - 60) // 2, 90, 110)
            buttons.append((enter_symbol, enter_rect))
            fenetre_principale.caracteresSPECIAUX.append((enter_symbol, enter_rect))


                    


            max_input_length = 8
            self.fenetre.fill(WHITE)
            # Afficher la zone de texte
            draw_button(input_text, (self.param['largeur']//2-100, (50), 200, 200), GRAY)

            # Afficher les boutons
            for button_text, rect in buttons:
                if button_text == self.clavierAZERTY[index[1]][index[0]] :
                    draw_button(button_text, rect, YELLOW)
                if button_text == self.caracteresSPECIAUX[index[1]][index[0]]:
                    draw_button(button_text, rect, YELLOW)
                else:
                    draw_button(button_text, rect, GRAY)

        main()

    def afficher_selecteur(self):#selecteur de jeu par Tony
        self.contenu = 4
        
        # Chemin vers l'image de fond
        background_image_path = "ui/asset\image_menu/6.jpg"  # Remplacez par le chemin de votre image
        background_image = pygame.image.load(background_image_path)
        background_image = pygame.transform.scale(background_image, (self.param["largeur"], self.param["hauteur"]))
        # Chemins vers les images des jeux (remplacez-les par les chemins réels de vos images)
        game_images = [
            "ui/asset\image_menu/1.jpeg",
            "ui/asset\image_menu/2.jpeg",
            "ui/asset\image_menu/3.jpeg",
            "ui/asset\image_menu/4.jpeg",
            "ui/asset\image_menu/1.jpeg"
        ]
        # Chargement des images
        game_images_surfaces = []
        for image_path in game_images:
            image = pygame.image.load(image_path)
            # Redimensionnez l'image pour l'adapter à l'affichage
            image = pygame.transform.scale(image, (100, 100))  # Redimensionner les images à 100x100 pixels
            game_images_surfaces.append(image)
        

        # Facteur de zoom pour l'image centrale
        zoom_factor = 1.5
        # Affichage de l'image de fond
        self.fenetre.blit(background_image, (0, 0))

        # Calcul des coordonnées de l'image centrale avec effet de zoom
        selected_game_image = game_images_surfaces[selected_index]
        selected_image_rect = selected_game_image.get_rect(midtop=(self.param["largeur"] // 2, self.param["hauteur"] // 2))
        selected_image_rect.width *= zoom_factor
        selected_image_rect.height *= zoom_factor
        selected_image_rect.center = (self.param["largeur"] // 2, self.param["hauteur"] // 2)
        zoomed_image = pygame.transform.scale(selected_game_image, (int(selected_image_rect.width), int(selected_image_rect.height)))

        # Affichage du jeu à gauche
        if selected_index > 0:
            left_game_image = game_images_surfaces[selected_index - 1]
            left_image_rect = left_game_image.get_rect(midtop=(self.param["largeur"] // 4, self.param["hauteur"] // 2))
            self.fenetre.blit(left_game_image, left_image_rect)

            # Affichage du numéro et du nom du jeu à gauche avec effet de pixelisation
            left_game_text = font.render(game_list[selected_index - 1], True, (255, 0, 0))  # Texte en rouge
            left_game_text = pygame.transform.scale(left_game_text, (left_game_text.get_width() // 4, left_game_text.get_height() // 4))
            left_game_text = pygame.transform.scale(left_game_text, (left_game_text.get_width() * 4, left_game_text.get_height() * 4))
            left_text_rect = left_game_text.get_rect(center=(self.param["largeur"] // 4, self.param["hauteur"] // 2 + 140))
            self.fenetre.blit(left_game_text, left_text_rect)

        # Affichage du jeu à droite
        if selected_index < len(game_list) - 1:
            right_game_image = game_images_surfaces[selected_index + 1]
            right_image_rect = right_game_image.get_rect(midtop=(3 * self.param["largeur"] // 4, self.param["hauteur"] // 2))
            self.fenetre.blit(right_game_image, right_image_rect)

            # Affichage du numéro et du nom du jeu à droite avec effet de pixelisation
            right_game_text = font.render(game_list[selected_index + 1], True, (255, 0, 0))  # Texte en rouge
            right_game_text = pygame.transform.scale(right_game_text, (right_game_text.get_width() // 4, right_game_text.get_height() // 4))
            right_game_text = pygame.transform.scale(right_game_text, (right_game_text.get_width() * 4, right_game_text.get_height() * 4))
            right_text_rect = right_game_text.get_rect(center=(3 * self.param["largeur"] // 4, self.param["hauteur"] // 2 + 140))
            self.fenetre.blit(right_game_text, right_text_rect)

        # Affichage du numéro et du nom du jeu sélectionnable au milieu avec effet de pixelisation
        selected_game_text = font.render(game_list[selected_index], True, (255, 0, 0))  # Texte en rouge
        selected_game_text = pygame.transform.scale(selected_game_text, (selected_game_text.get_width() // 4, selected_game_text.get_height() // 4))
        selected_game_text = pygame.transform.scale(selected_game_text, (selected_game_text.get_width() * 4, selected_game_text.get_height() * 4))
        
        # Ajustement pour remonter légèrement le nom du jeu du milieu
        selected_text_rect = selected_game_text.get_rect(center=(self.param["largeur"] // 2, self.param["hauteur"] // 2 + 130))
        
        # Affichage du numéro et du nom du jeu sélectionnable
        self.fenetre.blit(selected_game_text, selected_text_rect)

        # Affichage de l'image centrale
        self.fenetre.blit(zoomed_image, selected_image_rect)

    def afficher_rien(self):#script d'une page noir
            self.contenu = 0 #numéro associé
            self.fenetre.fill("black")

    def afficher_veille(self):
        self.contenu=2
        
        self.fenetre.fill("black")

    
param = {'hauteur':800,'largeur':800}#définition des parametres de la fenetre
fenetre_principale = FenetrePrincipale(param)#ouverture de la fenetre
#variable pour gerer l'incativité
derniereAction = time.time()
font = pygame.font.Font('ui/asset\PixelifySans-VariableFont_wght.ttf', 36)
namePlayer=""


#variable selecteur 
# Liste de jeux disponibles (vous pouvez ajouter/supprimer des jeux ici)
game_list = requests.get("http://127.0.0.1:8000/game/liste").json()["data"]
game_list = ["Jeu 1", "Jeu 2", "Jeu 3", "Jeu 4", "Jeu 5"]
selected_index = 0 
# Variable pour stocker le jeu sélectionné
selected_game = None

#variables clavier
global index, input_text

index = [0,0]
input_text = ""

def lire_fichier_json(nom_fichier, elements_deja_lus):
    try:
        with open(nom_fichier, 'r') as fichier:
            data = json.load(fichier)
            for element in data:
                if element not in elements_deja_lus:
                    return element
    except FileNotFoundError:
        print("Le fichier spécifié n'a pas été trouvé.")
        return None
    return None

elements_deja_lus = []  # Liste des éléments déjà lus

#programme principal qui gere le lancement des différentes algorythme du frontend.

fenetre_principale.afficher_veille()
while not fenetre_principale.stop:
    nouvel_element = lire_fichier_json("data/rfid_tag\data.json", elements_deja_lus)    
    if (time.time() - derniereAction) >= 5:
        fenetre_principale.afficher_deco()
        derniereAction = time.time()

    if nouvel_element and fenetre_principale.contenu==2:
        id_card=nouvel_element
        elements_deja_lus.append(nouvel_element)
        if "API.est_une_carte_deja_enregistrée(id_card)":
            print("API.se_connecte(id_card)")#uniquement si tu tiens les logs des connections dans ton a.pi sinon c'est pas important. oui mais avec pyton log()
            namePlayer = requests.get("http://127.0.0.1:8000/user/find/cardid?data="+str(id_card)).json() #arevoir
            fenetre_principale.afficher_selecteur()
        else :
            fenetre_principale.afficher_clavier()

    for event in pygame.event.get():
        derniereAction = time.time()
        if fenetre_principale.overlay == 1:
            fenetre_principale.overlay=0
        if fenetre_principale.contenu == 3:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_z:
                    index[1] = (index[1]-1)%3
                    fenetre_principale.afficher_clavier()
                elif event.key == pygame.K_q:
                    index[0] = (index[0] - 1)%10
                    if index[0] == -1:
                        
                        fenetre_principale.afficher_clavier()
                elif event.key == pygame.K_s:
                    index[1] = (index[1] + 1)%3
                    fenetre_principale.afficher_clavier()
                elif event.key == pygame.K_d:
                    index[0] = (index[0] + 1)%10
                    if index[0] == 11:
                        if index[1] == 1:
                            
                            fenetre_principale.afficher_clavier()
                if event.key == pygame.K_RETURN: 
                    if len(input_text)<8:
                        input_text = input_text + fenetre_principale.clavierAZERTY[index[1]][index[0]]
                        fenetre_principale.afficher_clavier()
                print(index)
                print(fenetre_principale.clavierAZERTY[index[1]][index[0]])
                print(input_text)
            # if "le joueur valide son nom" :
            #     print("API.create_nouvel_uttilisateur(id_card,input_text)")
            #     print("API.se_connecte(id_card)")#uniquement si tu tiens les logs des connections dans ton api sinon c'est pas important.
            #     fenetre_principale.afficher_selecteur()

        elif fenetre_principale.contenu == 4:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    selected_index = max(selected_index - 1, 0)
                elif event.key == pygame.K_d:
                    selected_index = min(selected_index + 1, len(game_list) - 1)
                elif event.key == pygame.K_RETURN:
                    # Enregistrez le jeu sélectionné dans la variable
                    selected_game = game_list[selected_index]
                    print("API.lancer_le_jeu(selected_game)")

        if event.type == pygame.QUIT:
            fenetre_principale.arreter_thread()

        elif event.type == pygame.KEYDOWN:
            #elif event.key == pygame.K_q:
            #    fenetre_principale.arreter_thread()
            if event.key == pygame.K_m :
                if not requests.get("http://127.0.0.1:8000/game/curent").json()["data"]["name"] == "null":
                    requests.put("http://127.0.0.1:8000/game/close")
                    fenetre_principale.afficher_selecteur
                else:
                    print(requests.get("http://127.0.0.1:8000/user/logout").json()["exit"])
                    fenetre_principale.afficher_veille()

# Fermez pygame et quittez le programme
pygame.quit()
sys.exit()
 