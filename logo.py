#The logo of the game
import pygame

def draw_logo(screen):
    font = pygame.font.SysFont("courier new", 64, bold=True)

    logo = font.render("SNAKE.exe", True, (186, 252, 3))

    screen.blit(logo, (100, 50))