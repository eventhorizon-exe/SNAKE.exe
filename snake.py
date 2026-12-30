# snake.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

#Snake's first sprite and movement logic
import pygame
import settings

body = [(5, 9), (4, 9), (3, 9)]   # head first
direction = (1, 0)                # moving right

def move():
    x, y = body[0]
    dx, dy = direction
    body.insert(0, (x + dx, y + dy))
    body.pop()

def draw_snake(screen):
    for index, (x, y) in enumerate(body):

        color = (0, 255, 0) if index == 0 else (0, 200, 0)

        rect = (
            x * settings.SIZE,
            y * settings.SIZE,
            settings.SIZE,
            settings.SIZE
        )

        pygame.draw.rect(screen, color, rect)

        pygame.draw.rect(screen, (190, 255, 0), rect, 2)

        if index == 0:
            # Draw eyes for the head
            #First eye
            pygame.draw.circle(
                screen, (0, 0, 0),
                (x * settings.SIZE + 28,
                 y * settings.SIZE + 12), 5
            )

            pygame.draw.circle(
                screen, (255, 255, 255),
                (x * settings.SIZE + 28,
                 y * settings.SIZE + 12), 2
            )
            #Second eye
            pygame.draw.circle(
                            screen, (0, 0, 0),
                            (x * settings.SIZE + 28,
                             y * settings.SIZE + 28), 5
            )
            pygame.draw.circle(
                screen, (255, 255, 255),
                (x * settings.SIZE + 28,
                 y * settings.SIZE + 28), 2
            )
def change_direction(key):
    global direction

    if key == pygame.K_UP:
        direction = (0, -1)

    elif key == pygame.K_DOWN:
        direction = (0, 1)

    elif key == pygame.K_LEFT:
        direction = (-1, 0)

    elif key == pygame.K_RIGHT:
        direction = (1, 0)           