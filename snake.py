# snake.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

import pygame
import random
import settings
import skin_saw_scaled_viper as skin_viper

body = [(5, 9), (4, 9), (3, 9)]  # head first
direction = (1, 0)               # moving right
food = (
    random.randrange(settings.COLS),
    random.randrange(settings.ROWS)
)

#Food generation
def draw_food(screen):
    x, y = food

    pygame.draw.circle(
        screen,
        settings.FOOD_COLOR,
        (
            x * settings.SIZE + settings.SIZE // 2,
            y * settings.SIZE + settings.SIZE // 2
        ),
        settings.SIZE // 3
    )

def move():
    x, y = body[0]
    dx, dy = direction

    new_x = (x + dx) % settings.COLS
    new_y = (y + dy) % settings.ROWS

    body.insert(0, (new_x, new_y))
    body.pop()


def draw_snake(screen, tick=0):
    for i in range(len(body) - 1, 0, -1):
        skin_viper.draw_viper_segment(
            screen, body[i], i, len(body), tick
        )

    skin_viper.draw_viper_head(screen, body[0], direction)


def change_direction(key):
    global direction

    if key == pygame.K_UP and direction != (0, 1): #Up
        direction = (0, -1)

    elif key == pygame.K_DOWN and direction != (0, -1): #Down
        direction = (0, 1)

    elif key == pygame.K_LEFT and direction != (1, 0):#Left
        direction = (-1, 0)

    elif key == pygame.K_RIGHT and direction != (-1, 0):#Right
        direction = (1, 0)
