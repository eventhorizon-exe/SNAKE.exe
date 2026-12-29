## Main entry point for SNAKE.exe
import pygame
import sys
import settings
from snake import draw_snake, change_direction, move
from board import draw_background
from logo import draw_logo

#Initialisation
pygame.init()
print("Display initialised:", pygame.display.get_init())

#Display
pygame.display.toggle_fullscreen()
screen= pygame.display.set_mode((settings.WIDTH,settings.HEIGHT))
pygame.display.set_caption("SNAKE.exe")
running= True

clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
           if event.type == pygame.QUIT:
               running=False
           if event.type == pygame.KEYDOWN:
               change_direction(event.key)   
    move()
    draw_background(screen)
    draw_logo(screen)
    draw_snake(screen)
    pygame.display.flip()
    clock.tick(10)

pygame.quit()
sys.exit()
            
    


    

    


    
