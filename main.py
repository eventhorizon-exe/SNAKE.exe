# main.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.
#.................................................................................................................

## Main entry point for SNAKE.exe
import pygame
import sys
import settings
import menu
from snake import draw_snake, change_direction, move
from board import draw_background
from logo import draw_logo

# Game states
MENU = "menu"
PLAYING = "playing"

game_state = MENU

#Initialisation
pygame.init()
print("Display initialised:", pygame.display.get_init())

#Display
screen = pygame.display.set_mode(
    (settings.WIDTH, settings.HEIGHT),
    pygame.RESIZABLE
)
pygame.display.set_caption("SNAKE.exe")
running= True

clock = pygame.time.Clock()
tick = 0
while running:
    tick += 1
    for event in pygame.event.get():
           if event.type == pygame.QUIT:
               running=False
           if event.type == pygame.KEYDOWN:
               if game_state == MENU:
                   game_state = PLAYING
               else:
                   change_direction(event.key)
    if game_state == PLAYING:
        move()
    draw_background(screen)
    draw_logo(screen)
    draw_snake(screen, tick)
    pygame.display.flip()
    clock.tick(10)

pygame.quit()
sys.exit()
            
    


    

    


    
