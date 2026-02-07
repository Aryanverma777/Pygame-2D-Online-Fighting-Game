# importing modules --------------------------------------------------------------------------

import time
import pygame
import random
from os.path import join
from animation import *

#VARIABLES -------------------------------------------------------------------------------------

size = (1080,720)
window_w, window_h = size
speed = 100

x = 100
y = 100

FPS = 60

#class fothe sprite to get the accuracy frame



#SETUP ----------------------------------------------------------------------------------------
pygame.init()
display = pygame.display.set_mode(size)
clock = pygame.time.Clock()


# loading the images --------------------------------------------------------------------------

background = pygame.image.load("background.jpg").convert()
background = pygame.transform.scale(background,(window_w,window_h))

attack1 = frames(join('Fighter','Attack_1.png'))
attack2 = frames(join('Fighter','Attack_2.png'))
attack3 = frames(join('Fighter','Attack_3.png'))
idle = frames(join('Fighter','idle.png'))
run = frames(join('Fighter','run.png'))

player_frames = [idle,attack1,attack2,attack3,run]
frame_s = [6,4,3,4,8]

player = Player(128*2,128*2,player_frames,frame_s)

eattack1 = frames(join('Countess_Vampire','Attack_1.png'))
eattack2 = frames(join('Countess_Vampire','Attack_2.png'))
eattack3 = frames(join('Countess_Vampire','Attack_3.png'))
eidle = frames(join('Countess_Vampire','Idle.png'))
erun = frames(join('Countess_Vampire','Run.png'))
eframes = [eidle,eattack1,eattack2,eattack3,erun]
eframe_s = [6,4,3,4,8]

enemy = Player(128*2,128*2,eframes,eframe_s)

# showing the display -------------------------------------------------------------------------

running = True

while running:

    # calculating delta time ----------------------------------------------------------------
    dt = clock.tick(FPS) / 1000.0    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # key binds --------------------------------------------------------------------------------
    


    # checking borders -------------------------------------------------------------------


    

    
    
    #moving element to screen ----------------------------------------------------------------

    display.fill((0,0,0))   # clear the screen
    display.blit(background,(0,0,window_w,window_h))

    player.update_frame()
    player.move(window_w,window_h)
    player.draw(display)

    enemy.update_frame()
    #enemy.move(window_w,window_h)
    enemy.draw(display)


    # updating the screen for the next frame ---------------------------------------------------



    pygame.display.flip()




#closing the window ---------------------------------------------------------------------------

pygame.quit()