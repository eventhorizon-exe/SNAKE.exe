
# menu.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

# Main menu of the game

import pygame
import settings

BUTTON_COLOUR = (145, 108, 72)
BUTTON_HOVER = (180, 140, 95)
BUTTON_BORDER = (74, 48, 28)
TEXT_COLOUR = (255, 235, 190)

sound_on = True


def draw_menu(screen, click_pos=None):
    global sound_on

    width = screen.get_width()
    height = screen.get_height()

    font = pygame.font.Font("Oxanium-Bold.ttf", 27)

    buttons = [
        ("NEW GAME", "NEW_GAME"),
        ("CONTINUE", "CONTINUE"),
        ("SKINS", "SKINS"),
        ("LEVEL", "LEVEL"),
        ("GAME TYPE", "GAME_TYPE"),
        ("HIGH SCORES", "HIGH_SCORES"),
        (f"SOUND: {'ON' if sound_on else 'OFF'}", "SOUND"),
    ]

    button_width = 340
    button_height = 52
    gap = 10

    total_height = len(buttons) * button_height + (len(buttons) - 1) * gap

    start_y = max(155, (height - total_height) // 2 + 70)

    for i, (label, action) in enumerate(buttons):

        button = pygame.Rect(
            width // 2 - button_width // 2,
            start_y + i * (button_height + gap),
            button_width,
            button_height
        )

        mouse_pos = pygame.mouse.get_pos()

        if button.collidepoint(mouse_pos):
            colour = BUTTON_HOVER
        else:
            colour = BUTTON_COLOUR

        pygame.draw.rect(
            screen, colour, button, border_radius=12
        )

        pygame.draw.rect(
            screen, BUTTON_BORDER, button, 3, border_radius=12
        )

        text = font.render(label, True, TEXT_COLOUR)
        text_rect = text.get_rect(center=button.center)
        screen.blit(text, text_rect)

        if click_pos is not None and button.collidepoint(click_pos):

            if action == "SOUND":
                sound_on = not sound_on
                return "SOUND"

            return action

    return None
