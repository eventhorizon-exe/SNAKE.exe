
# snake.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

# Snake movement and body logic.

import pygame
import settings
import skin_viper

body = [(5, 9), (4, 9), (3, 9)]  # head first
direction = (1, 0)               # moving right


def move():
    x, y = body[0]
    dx, dy = direction
    body.insert(0, (x + dx, y + dy))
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
