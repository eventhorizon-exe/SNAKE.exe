# snake.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

#Snake's first sprite and movement logic. This is inspired by the saw-scaled viper.
import pygame
import settings
import math

body = [(5, 9), (4, 9), (3, 9)]   # head first
direction = (1, 0)                # moving right

def move():
    x, y = body[0]
    dx, dy = direction
    body.insert(0, (x + dx, y + dy))
    body.pop()

def draw_viper_head(screen, pos, direction):
    x, y = pos

    x *= settings.SIZE
    y *= settings.SIZE

    size = settings.SIZE
    cx = x + size // 2
    cy = y + size // 2

    if direction == (1, 0):  # Right
        points = [
            (x, y-2),
            (x + size + 4, cy),
            (x, y + size + 2)
        ]
        eyes = [(x + 8, y + 10), (x + 8, y + 30)]

    elif direction == (-1, 0):  # Left
        points = [
            (x + size + 4, y-2),
            (x - 4, cy),
            (x + size + 4, y + size + 2)
        ] 
        eyes = [(x + 32,y + 10), (x + 32,y + 30)]

    elif direction == (0, -1):  # Up
        points = [
            (x - 2, y + size),
            (cx, y - 4),
            (x + size + 2, y + size)
        ] 
        eyes = [(x + 10,y + 32), (x + 30,y + 32)]

    else:  # Down
        points = [
            (x - 2, y),
            (cx, y + size + 4),
            (x + size + 2, y)
        ] 
        eyes = [(x + 10,y + 8), (x + 30,y + 8)]

    pygame.draw.polygon(screen, settings.VIPER_BASE, points)
    pygame.draw.polygon(screen, settings.VIPER_DARK, points, 2)

    for ex, ey in eyes:
        pygame.draw.circle(screen, settings.EYE_GOLD, (ex, ey), 5)
        pygame.draw.line(screen, (0, 0, 0), (ex, ey - 3), (ex, ey + 3), 2)

def draw_viper_segment(screen, pos, index, total_len, tick):
    x, y = pos

    x *= settings.SIZE
    y *= settings.SIZE

    rect = pygame.Rect(x, y, settings.SIZE, settings.SIZE)

    if index >= total_len - 3:
        shrink = (index - (total_len - 4)) * 3
        wiggle = int(math.sin(tick * 0.8 + index) * 2)

        rect = pygame.Rect(
            x + shrink // 2 + wiggle,
            y + shrink // 2,
            settings.SIZE - shrink,
            settings.SIZE - shrink
        )

    pygame.draw.rect(
        screen,
        settings.VIPER_BASE,
        rect,
        border_radius=6
    )

    cx, cy = rect.center

    if index % 2 == 0:
        diamond = [
            (cx, rect.top + 3),
            (rect.right - 3, cy),
            (cx, rect.bottom - 3),
            (rect.left + 3, cy)
        ]

        pygame.draw.polygon(screen, settings.VIPER_LIGHT, diamond)
        pygame.draw.circle(screen, settings.VIPER_DARK, (cx, cy), 3)

    else:
        pygame.draw.circle(screen, settings.VIPER_DARK, (cx, cy), 4)

def draw_snake(screen, tick=0):
    for i in range(len(body) - 1, 0, -1):
        draw_viper_segment(screen, body[i], i, len(body), tick)

    draw_viper_head(screen, body[0], direction)

def change_direction(key):
    global direction

    if key == pygame.K_UP and direction != (0, 1):
        direction = (0, -1)

    elif key == pygame.K_DOWN and direction != (0, -1):
        direction = (0, 1)

    elif key == pygame.K_LEFT and direction != (1, 0):
        direction = (-1, 0)

    elif key == pygame.K_RIGHT and direction != (-1, 0):
        direction = (1, 0)