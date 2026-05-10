from Global_Variables import *
import math

enemies = dict()
#COmportment functions


def basic(life, damage, pos, player_pos, delta_t):
    x,y = pos
    u,v = player_pos
    N = math.sqrt( (x-u)**2 + (y-v)**2)
    dir = ((u-x)/N, (v-y)/N)
    mvt = m(dir, 150*delta_t)
    return mvt[0] + x , mvt[1] + y

#Defining enemies

enemies["Rat"] = ("Rat", 5, 1, "rat.png", basic)