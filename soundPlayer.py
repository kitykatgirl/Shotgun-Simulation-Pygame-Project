import pygame

pygame.mixer.init()

sounds = {
    "jam": pygame.mixer.Sound("Sounds/jam.ogg"),
    "loadshell": pygame.mixer.Sound("Sounds/loadshell.ogg"),
    "rack": pygame.mixer.Sound("Sounds/rack.ogg"),
    "safety": pygame.mixer.Sound("Sounds/safety.ogg"),
    "shot": pygame.mixer.Sound("Sounds/shot.ogg"),
    "trigger": pygame.mixer.Sound("Sounds/trigger.ogg"),
    "unrack": pygame.mixer.Sound("Sounds/unrack.ogg"),
}

def play_sound(sound_index:str):
    sounds[sound_index.lower()].play()

