# logo.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

#The logo of the game
import pygame

def draw_logo(screen):
    # SNAKE.exe
    font_1 = pygame.font.Font("Oxanium-ExtraBold.ttf", 100)
    logo_1 = font_1.render("SNAKE.exe", True, (0, 70, 30))
    logo_rect1 = logo_1.get_rect(center=(screen.get_width() // 2, 82))
    screen.blit(logo_1, logo_rect1)

    font_2 = pygame.font.Font("Oxanium-Bold.ttf", 88)
    logo_2 = font_2.render("SNAKE.exe", True, (0, 180, 60))
    logo_rect_2 = logo_2.get_rect(center=(screen.get_width() // 2, 82))
    screen.blit(logo_2, logo_rect_2)

    font_3 = pygame.font.Font("Oxanium-SemiBold.ttf", 76)
    logo_3 = font_3.render("SNAKE.exe", True, (186, 252, 3))
    logo_rect_3 = logo_3.get_rect(center=(screen.get_width() // 2, 82))
    screen.blit(logo_3, logo_rect_3)