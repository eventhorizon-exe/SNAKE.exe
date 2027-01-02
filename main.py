# main.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.
#.................................................................................................................
#Imports
import pygame
import sys
import settings
import menu
import skins

from snake import draw_snake, change_direction, move, draw_food
from board import draw_background
from logo import draw_logo

# Game states
MENU = "menu"
PLAYING = "playing"
SKINS = "skins"

game_state = MENU

# Initialisation
pygame.init()

# Display
screen = pygame.display.set_mode(
    (settings.WIDTH, settings.HEIGHT),
    pygame.RESIZABLE
)

pygame.display.set_caption("SNAKE.exe")

running = True
clock = pygame.time.Clock()
tick = 0

current_skin = skins.get_selected_skin()
skin_background = skins.load_background(current_skin)

# Main game loop
while running:

    tick += 1
    click_pos = None

    # Event handling
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            settings.COLS = event.w // settings.SIZE
            settings.ROWS = event.h // settings.SIZE
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                click_pos = event.pos

        elif event.type == pygame.KEYDOWN:
            if game_state == PLAYING:
                change_direction(event.key)

  
    # Drawing
    if game_state == PLAYING:
        background = pygame.transform.scale(
            skin_background,
            screen.get_size()
        )
        screen.blit(background, (0, 0))
    else:
        draw_background(screen)

    if game_state == MENU:

        draw_logo(screen)

        action = menu.draw_menu(screen, click_pos)

        if action == "NEW_GAME":
            game_state = PLAYING

        elif action == "SKINS":
            game_state = SKINS

    elif game_state == PLAYING:

        move()
        draw_snake(screen, tick)
        draw_food(screen)
    
    elif game_state == SKINS:

        pass

    pygame.display.flip()
    clock.tick(10)

# Quit
pygame.quit()
sys.exit()

    


    
