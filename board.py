# board.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

import pygame
import settings
def draw_background(screen):
    screen.fill((0, 0, 0))
    pygame.draw.line(screen, settings.GRID_COLOUR, (0, 0), (settings.WIDTH, 0), 2)
    pygame.draw.line(screen, settings.GRID_COLOUR, (0, 0), (0, settings.HEIGHT), 2)
    for i in range(settings.COLS + 1):
        x = i * settings.SIZE
        pygame.draw.line(
            screen,
            settings.GRID_COLOUR,
            (x, 0),
            (x, settings.HEIGHT),
            1,
        )
    for i in range(settings.ROWS + 1):
        y = i * settings.SIZE
        pygame.draw.line(
            screen,
            settings.GRID_COLOUR,
            (0, y),
            (settings.WIDTH, y),
            1,
        )    
    