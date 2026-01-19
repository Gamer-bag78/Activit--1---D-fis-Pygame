import pygame, sys
from pygame.locals import QUIT
import time

pygame.init()

fenetre = pygame.display.set_mode((400, 300))

pygame.display.set_caption('Mon jeu avec Pygame')

def dessinner() : 
    fenetre.fill("#00F8F4")
    pygame.draw.rect(fenetre, "#F9DF9E", (50, 10, 200, 250))
    pygame.draw.circle(fenetre, "#9EF9F5", (200, 60), 40, 4)
    pygame.draw.circle(fenetre, "#B9F99E", (100, 60), 40)
    pygame.draw.circle(fenetre, "#F99E9E", (100, 60), 20)
    pygame.draw.ellipse(fenetre, "#EB9EF9", (60, 170, 180, 80))
    pygame.draw.polygon(fenetre, "#FF0000", [[10, 140], [160, 150], [160, 100]], 5)
    pygame.display.update()

FPS = 1000
while True:
    temps = time.time()
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    dessinner()
    horloge = pygame.time.Clock()
    horloge.tick(FPS)
    print("Durée en (s) : ", time.time() - temps)
    pygame.display.update()



