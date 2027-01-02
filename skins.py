# skins.py
# Copyright (c) 2026 eventhorizon-exe
#
# This project is licensed under the MIT License.
# See the LICENSE file for details.

import pygame
from pathlib import Path
import skin_saw_scaled_viper as skin_viper

SKIN_LIST = [
    {
        "name": "SAW-SCALED VIPER",
        "biome": "DESERT",
        "renderer": skin_viper,
        "background": "backgrounds/desert.png"
    }
]

selected_skin = 0

def load_background(skin):
    path = Path(__file__).parent / skin["background"]
    image = pygame.image.load(str(path)).convert()
    return image


def get_selected_skin():
    return SKIN_LIST[selected_skin]