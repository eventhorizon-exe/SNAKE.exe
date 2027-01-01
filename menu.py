# menu.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

#Main menu of the game

import pygame
import settings

play_button = pygame.Rect(
    settings.WIDTH // 2 - 100,
    settings.HEIGHT // 2 - 50,
    200,
    100
)
BUTTON_COLOUR = (145, 108, 72)
BUTTON_HOVER = (180, 140, 95)
BUTTON_BORDER = (74, 48, 28)

def draw_menu(screen):
    mouse_pos = pygame.mouse.get_pos()
   
    if play_button.collidepoint(mouse_pos):
        colour = BUTTON_HOVER
    else:
        colour = BUTTON_COLOUR

    pygame.draw.rect(screen, colour, play_button, border_radius=12)
    pygame.draw.rect(screen, BUTTON_BORDER, play_button, 3, border_radius=12)

    font = pygame.font.Font("Oxanium-Bold.ttf", 36)
    text = font.render("PLAY", True, (255, 235, 190))
    text_rect = text.get_rect(center=play_button.center)
    screen.blit(text, text_rect)
    text_rect = text.get_rect(center=play_button.center)