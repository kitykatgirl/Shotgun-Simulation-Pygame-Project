import random

import pygame

import soundPlayer

# shotgun simulation made by:
# EVIL Katie @ https://github.com/kitykatgirl

#             |\      _,,,---,,_
#       ZZZzz /,`.-'`'    -.  ;-;;,_        cat made by:
#            |,4-  ) )-,_. ,\ (  `'-'       Felix Lee @ https://www.asciiart.eu/art/541e3ee2d56759f6
#           '---''(_/--'  `-'\_)
############################################################################
#        CLASSES (and a function too)
############################################################################

def debug_print(string:str):
    if debugMode:
        print(string)
    return None

class Shotgun:
    def __init__(self):
        self.magazine = 0
        self.rack_state = False
        self.loading_shell = False
        self.current_shell = 0 # 0 - none, 1 - good, 3 - used
        self.jammed = False
        self.safety = False
    def load_shell(self):
        if self.magazine < 6:
            self.magazine += 1
            soundPlayer.play_sound("loadshell")
            debug_print("Shotgun - Shell loaded")
        else:
            self.jammed = True
            soundPlayer.play_sound("jam")
            debug_print("Shotgun - Shell not loaded, magazine full, jammed")
        return None
    def rack(self):
        self.jammed = False
        if not self.rack_state:
            self.rack_state = True
            soundPlayer.play_sound("rack")
            debug_print("Shotgun - Racked")
            if self.current_shell != 0:
                self.current_shell = 0
                debug_print("Shotgun - Shell ejected")
            if self.magazine > 0:
                self.magazine -= 1
                self.loading_shell = True
                debug_print("Shotgun - Shell loading into barrel")
        return None
    def unrack(self):
        if self.rack_state:
            self.rack_state = False
            soundPlayer.play_sound("unrack")
            debug_print("Shotgun - Unracked")
            if self.loading_shell:
                self.loading_shell = False
                self.current_shell = 1
                debug_print("Shotgun - Shell racked into barrel")
        return None
    def shoot(self):
        soundPlayer.play_sound("trigger")
        if not self.safety:
            if not self.rack_state:
                if self.current_shell == 1:
                    if self.jammed:
                        debug_print("Shotgun - Jammed")
                    elif random.randint(1, 20) == 1:
                        self.jammed = True
                        soundPlayer.play_sound("jam")
                        debug_print("Shotgun - Jammed")
                    else:
                        soundPlayer.play_sound("shot")
                        self.current_shell = 3
                else:
                    debug_print("Shotgun - Shell state incorrect")
            else:
                debug_print("Shotgun - Rack state incorrect")
        else:
            debug_print("Shotgun - Safety on")
        return None
    def toggle_safety(self):
        self.safety = not self.safety
        soundPlayer.play_sound("safety")
        debug_print("Shotgun - Safety toggled")
    def draw(self):
        text_surface = font.render(f"shotgun\nmagazine={self.magazine}\nrack_state={self.rack_state}\nloading_shell={self.loading_shell}\ncurrent_shell={self.current_shell}\njammed={self.jammed}\nsafety={self.safety}", True, (255, 255, 255), (90, 90, 90))
        screen.blit(text_surface, (10, screen.get_height()-210))

class Rack:
    def __init__(self,width, height, x_pos, y_pos):
        self.width = width
        self.height = height
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.rect = pygame.Rect(self.x_pos, self.y_pos, self.width, self.height)
    def draw(self):
        text_surface = font.render("rack", True, (255, 255, 255),(90, 90, 90))
        pygame.draw.rect(screen, (100,150,200), self.rect)
        screen.blit(text_surface, (self.x_pos, self.y_pos))
        return None
    def update_rect(self):
        self.rect = pygame.Rect(self.x_pos, self.y_pos, self.width, self.height)
        return None
    def check_mouse_collisions(self):
        return self.rect.collidepoint(pygame.mouse.get_pos())
    def move_to_mouse_x_pos(self):
        x_to_go = pygame.mouse.get_pos()[0] - (self.width / 2)
        bind_left = 615
        bind_right = 822
        if x_to_go >= bind_left:
            self.x_pos = x_to_go
            self.update_rect()
        else:
            self.x_pos = bind_left
            self.update_rect()
            shotgun.rack()
            return None

        if x_to_go <= bind_right:
            self.x_pos = x_to_go
            self.update_rect()
            return None
        else:
            self.x_pos = bind_right
            self.update_rect()
            shotgun.unrack()
            return None

class AmmoBox:
    def __init__(self, side,x_pos,y_pos):
        self.side = side
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.rect = pygame.Rect(self.x_pos, self.y_pos, self.side, self.side)
    def draw(self):
        text_surface = font.render("ammo box", True, (255, 255, 255),(90, 90, 90))
        pygame.draw.rect(screen, (10,150,10), self.rect)
        screen.blit(text_surface, (self.x_pos, self.y_pos))
        return None
    def check_mouse_collisions(self):
        return self.rect.collidepoint(pygame.mouse.get_pos())

class Trigger:
    def __init__(self, width, height, x_pos, y_pos):
        self.width = width
        self.height = height
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.rect = pygame.Rect (self.x_pos, self.y_pos, self.width, self.height)
    def draw(self):
        text_surface = font.render("trigger", True, (255, 255, 255),(90, 90, 90))
        pygame.draw.rect(screen, (255,0,0), self.rect)
        screen.blit(text_surface, (self.x_pos, self.y_pos))
        return None
    def check_mouse_collisions(self):
        return self.rect.collidepoint(pygame.mouse.get_pos())

class Safety:
    def __init__(self, side, x_pos, y_pos):
        self.side = side
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.rect = pygame.Rect (self.x_pos, self.y_pos, self.side, self.side)
    def draw(self):
        text_surface = font.render("safety", True, (255, 255, 255),(90, 90, 90))
        pygame.draw.rect(screen, (0, 200, 200), self.rect)
        screen.blit(text_surface, (self.x_pos + self.side/1.5, self.y_pos + self.side/1.5))
        return None
    def check_mouse_collisions(self):
        return self.rect.collidepoint(pygame.mouse.get_pos())

############################################################################
#        MAIN LOGIC AND STUFF
############################################################################

pygame.init()

font = pygame.font.SysFont("Arial", 25)

screen = pygame.display.set_mode((1378, 720))
clock = pygame.time.Clock()

# base
shotgun = Shotgun()
shotgunTexture = pygame.image.load("Textures/shotgun.png").convert_alpha()
shotgunTexture = pygame.transform.scale(shotgunTexture, (1378, 394))

# rack
rack = Rack(308, 113, 822, 207)
rackTexture = pygame.image.load("Textures/rack.png").convert_alpha()
rackTexture = pygame.transform.smoothscale(rackTexture, (rack.width,rack.height))

# ammo box
ammobox = AmmoBox(250, screen.get_width()-260, screen.get_height()-200)
ammoboxTexture = pygame.image.load("Textures/12gaugebox.png").convert_alpha()
ammoboxTexture = pygame.transform.scale(ammoboxTexture, (250, 250))
ammoboxTexture = pygame.transform.rotate(ammoboxTexture, 10)

# trigger
trigger = Trigger(150,60,240,280)

# safety
safety = Safety(25,420,260)

############################################################################
#        GAME RUNNING LOGIC
############################################################################

running = True
debugMode = True # True - debug mode on   False - debug mode off
mouse_down_collides_box = False

while running:

    screen.fill((30, 30, 40))

    if mouse_down_collides_box:
        rack.move_to_mouse_x_pos()

    screen.blit(shotgunTexture, (0, 100))
    screen.blit(rackTexture, rack)
    screen.blit(ammoboxTexture, ammobox)
    if debugMode:
        rack.draw()
        ammobox.draw()
        trigger.draw()
        shotgun.draw()
        safety.draw()

    pygame.display.flip()
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            debug_print("Quit")
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            debug_print("Mouse - down")
            if rack.check_mouse_collisions():
                debug_print("Mouse - Dragging rack")
                mouse_down_collides_box = True
            elif ammobox.check_mouse_collisions():
                debug_print("Mouse - Clicked ammo box")
                shotgun.load_shell()
            elif trigger.check_mouse_collisions():
                debug_print("Mouse - Clicked trigger")
                shotgun.shoot()
            elif safety.check_mouse_collisions():
                debug_print("Mouse - Clicked safety")
                shotgun.toggle_safety()
        if event.type == pygame.MOUSEBUTTONUP:
            debug_print("Mouse - up")
            mouse_down_collides_box = False

pygame.quit()

