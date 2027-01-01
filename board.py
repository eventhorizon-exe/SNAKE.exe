# board.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

import pygame
import settings
def draw_background(screen):
    screen.fill(settings.BG_SAND)
    width = screen.get_width()
    height = screen.get_height()
    
    for x in range(0, width + settings.SIZE, settings.SIZE):
        pygame.draw.line(
            screen,
            settings.GRID_LINE,
            (x, 0),
            (x, height),
            1
        )

    for y in range(0, height + settings.SIZE, settings.SIZE):
        pygame.draw.line(
            screen,
            settings.GRID_LINE,
            (0, y),
            (width, y),
            1
        )
        