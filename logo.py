# logo.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

#The logo of the game
import pygame

def draw_logo(screen):
    font = pygame.font.SysFont("courier new", 64, bold=True)

    logo = font.render("SNAKE.exe", True, (186, 252, 3))

    screen.blit(logo, (100, 50))