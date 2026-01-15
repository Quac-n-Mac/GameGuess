import pygame, math, random
from pygame.locals import *
pygame.init()
screen = pygame.display.set_mode((650,650))
playing = True

bg = pygame.image.load("images/Games.png")
bg = pygame.transform.scale(bg,(650,650))

texts = ["Candy Crush", "Ludo", "Temple Run", "Subway Surfer"]
font = pygame.font.SysFont("arial", 30)






screen.blit(bg, (0,0))
text1= font.render(texts[0], True, "red")
text2= font.render(texts[1], True, "green")
text3= font.render(texts[2], True, "yellow")
text4= font.render(texts[3], True, "blue")
screen.blit(text1, (300,50))
screen.blit(text2, (300,220))
screen.blit(text3, (300,390))
screen.blit(text4, (300,560))

pygame.display.update()
while playing:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            playing = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            pygame.draw.circle(screen, "white", pos, 10, 0)
            pygame.display.update()
        if event.type == pygame.MOUSEBUTTONUP:
            pos2 = pygame.mouse.get_pos()
            pygame.draw.line(screen, "white", pos, pos2, 10)
            pygame.draw.circle(screen, "white", pos2, 10, 0)