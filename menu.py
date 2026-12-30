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

def draw_menu(screen):
    pygame.draw.rect(screen, (0, 111, 248), play_button)
    