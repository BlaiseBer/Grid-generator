import pygame as pg
import math
from Class import *
from Stage_Generation_v2 import gen_level
from Global_Variables import *
from Enemies import enemies

pg.init()
pg.font.init()


#INITIALISTATION DES VARIABLES ----------------------------------------------------------------------------------
run = True
delta_time = 0.1
menu = True
screen_width = 1920
screen_height = 1080
player = Player(health_start, (screen_width / 2, screen_height / 2), False, (0, -1), 0)
player_cd = PlayerCd(0,0, 0)
coord = n//2, n//2
i,j = coord
stage = gen_level(n, "Green")
MOB = []

#ECRAN ----------------------------------------------------------------------------------------------------------
screen = pg.display.set_mode((screen_width, screen_height))

#CLOCK ----------------------------------------------------------------------------------------------------------
clock = pg.time.Clock()

#FONCTIONS UTILES -----------------------------------------------------------------------------------------------

def dash_f(t):
    return T_speed * (1 + 2 * math.sin(math.pi * (1 - math.exp(-4 * t / T_tf_dash)))) * delta_time


#MAIN LOOP ------------------------------------------------------------------------------------------------------
while run :
    screen.fill((0,0,0))

    #LOOP DEPENDENT VARIABLES
    d = T_speed * delta_time #deplacement
    delta_time = clock.tick(T_framerate) / 1000
    delta_time = max(min(delta_time, 0.1) , 0.001) #time lapsed calculation

    #MENU
    if menu:
        start_button = pg.Rect(screen_width/2 - 100, screen_height/2 - 50, 200, 100)
        pg.draw.rect(screen, pg.Color('red'), start_button)
        text_start = pg.font.SysFont("Arial", 50).render("Start", True, (0, 0, 0))
        screen.blit(text_start, (screen_width/2 - 60, screen_height/2 - 30))
        mouse = pg.mouse.get_pressed()
        if mouse[0]:
            menu = False
        key = pg.key.get_pressed()
        if key[pg.K_ESCAPE] and player_cd.escape <= 0:
            run = False
    #INGAME
    if not menu:
        # SPRITES

        sprite = pg.Rect(*player.pos(), 50, 50)
        player_hitbox = pg.Rect(*player.pos(), 50, 50)
        health_bar = pg.font.SysFont("Arial", 50).render(str(player.health), True, (255, 0, 0))


        # DRAWING ROOM
         # DOORS
        position = [(250, screen_height // 2 - 75), (screen_width//2 - 75, 150), (screen_width - 280, screen_height // 2 - 140), (screen_width//2 - 75, screen_height -200)]
        for k in range(4):
            if stage[i][j].enter[k] == 1:
                door = pg.image.load("porte.png")
                door = pg.transform.scale(door, (150, 50))
                door = pg.transform.rotate(door, 90*(1-k))
                if k==1 or k==3:
                    door_collider = pg.Rect(*position[k], 150, 50)
                else:
                    door_collider = pg.Rect(*position[k], 50, 150)
                screen.blit(door, position[k])
                if player_hitbox.colliderect(door_collider):
                    if k == 0:
                        j -= 1
                        player.xpos, player.ypos = screen_width // 2, screen_height // 2
                    if k == 1:
                        i -= 1
                        player.xpos, player.ypos = screen_width // 2, screen_height // 2
                    if k == 2:
                        j += 1
                        player.xpos, player.ypos = screen_width // 2, screen_height // 2
                    if k == 3:
                        i += 1
                        player.xpos, player.ypos = screen_width // 2, screen_height // 2
                    MOB = []
                    for mob in stage[i][j].mob:
                        MOB.append( Enemy(*enemies[mob[1]] , mob[0]))
         #ENEMIES
        for mob in MOB:
            mob_hitbox = pg.Rect(math.floor(mob.pos[0]) , math.floor(mob.pos[1]), 100, 100)
            mob_sprite = pg.image.load(mob.sprite)
            mob_sprite = pg.transform.scale(mob_sprite, (100, 100))
            screen.blit(mob_sprite, mob.pos)
            mob.pos = mob.act(mob.life, mob.damage, mob.pos, player.pos(), delta_time)
            collision = player_hitbox.colliderect(mob_hitbox)
            if collision and player_cd.hit <= 0:
                player.health -= 1
                player_cd.hit = grace_time

        #DRAWING  AND COLLISION DETECTION
        pg.draw.rect(screen, (255, 255, 0), sprite)
        screen.blit(health_bar, (210, 130))

        # KEY HANDLING
         # DOUBLE KEY HANDLING
        key = pg.key.get_pressed()
        if key[pg.K_ESCAPE]:
            menu = True
            player_cd.escape = 1
        if key[pg.K_z] and key[pg.K_d] and player.t_dash < T_tf_dash/5:
            u = m((1, -1), 1 / math.sqrt(2))
            player.xpos += m(u, d)[0]
            player.ypos += m(u, d)[1]
            player.face = u
        elif key[pg.K_d] and key[pg.K_s] and player.t_dash < T_tf_dash/5:
            u = m((1, 1), 1 / math.sqrt(2))
            player.xpos += m(u, d)[0]
            player.ypos += m(u, d)[1]
            player.face = u
        elif key[pg.K_q] and key[pg.K_s] and player.t_dash < T_tf_dash/5:
            u = m((-1, 1), 1 / math.sqrt(2))
            player.xpos += m(u, d)[0]
            player.ypos += m(u, d)[1]
            player.face = u
        elif key[pg.K_q] and key[pg.K_z] and player.t_dash < T_tf_dash/5:
            u = m((-1, -1), 1 / math.sqrt(2))
            player.xpos += m(u, d)[0]
            player.ypos += m(u, d)[1]
            player.face = u

         # SINGLE KEY HANDLING
        elif key[pg.K_q] and player.t_dash < T_tf_dash/5 : #movement keys
            player.xpos -= d
            player.face = (-1, 0)
        elif key[pg.K_d] and player.t_dash < T_tf_dash/5:
            player.xpos += d
            player.face = (1, 0)
        elif key[pg.K_s] and player.t_dash < T_tf_dash/5:
            player.ypos += d
            player.face = (0, 1)
        elif key[pg.K_z] and player.t_dash < T_tf_dash/5:
            player.ypos -= d
            player.face = (0, -1)
        if key[pg.K_SPACE] and player_cd.dash <= 0: #dash
            player.dashing = True
            player_cd.dash = T_cooldown_dash + T_tf_dash

        #DASH HANDLING
        if player.dashing and player.t_dash < T_tf_dash:
            player.xpos += m(player.face, dash_f(player.t_dash))[0]
            player.ypos += m(player.face, dash_f(player.t_dash))[1]
            player.t_dash += delta_time
            player_cd.hit = T_tf_dash
        if player.dashing and player.t_dash >= T_tf_dash:
            player.dashing = False
            player.t_dash = 0

    #EVENT HANDLING
    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False

    #COOLDOWN HANDLING
    if player_cd.dash > 0:
        player_cd.dash += -delta_time
    if player_cd.escape > 0:
        player_cd.escape += -delta_time
    if player_cd.hit > 0:
        player_cd.hit += -delta_time
    if player.health <= 0:
        run = False
    #DISPLAY UPDATES
    pg.display.update()
pg.quit()


