from Global_Variables import n
import random as rd

dRoom = dict()

dRoom[(0,0,0,1)] = [('Entry', [0,0,0,1], 0, 0, [((500, 500), "Rat"), ((100, 100), "Rat")] )]
dRoom[(0,0,1,0)] = [('Entry', [0,0,1,0], 0, 0, [((900, 500), "Rat"), ((900, 100), "Rat")] )]
dRoom[(0,0,1,1)] = [('Entry', [0,0,1,1], 0, 0, [((500, 500), "Rat"), ((100, 200), "Rat")] )]
dRoom[(0,1,0,0)] = [('Entry', [0,1,0,0], 0, 0, [((500, 900), "Rat"), ((100, 100), "Rat")] )]
dRoom[(0,1,0,1)] = [('Entry', [0,1,0,1], 0, 0, [((200, 200), "Rat"), ((100, 100), "Rat")] )]
dRoom[(0,1,1,0)] = [('Entry', [0,1,1,0], 0, 0, [((500, 500), "Rat"), ((200, 100), "Rat")] )]
dRoom[(0,1,1,1)] = [('Entry', [0,1,1,1], 0, 0, [((200, 500), "Rat"), ((100, 100), "Rat")] )]
dRoom[(1,0,0,0)] = [('Entry', [1,0,0,0], 0, 0, [((500, 200), "Rat"), ((900, 600), "Rat")] )]
dRoom[(1,0,0,1)] = [('Entry', [1,0,0,1], 0, 0, [((500, 500), "Rat"), ((100, 100), "Rat")] )]
dRoom[(1,0,1,0)] = [('Entry', [1,0,1,0], 0, 0, [((500, 600), "Rat"), ((100, 100), "Rat")] )]
dRoom[(1,0,1,1)] = [('Entry', [1,0,1,1], 0, 0, [((900, 500), "Rat"), ((2000, 900), "Rat")] )]
dRoom[(1,1,0,0)] = [('Entry', [1,1,0,0], 0, 0, [((500, 500), "Rat"), ((600, 100), "Rat")] )]
dRoom[(1,1,0,1)] = [('Entry', [1,1,0,1], 0, 0, [((600, 500), "Rat"), ((100, 100), "Rat")] )]
dRoom[(1,1,1,0)] = [('Entry', [1,1,1,0], 0, 0, [((500, 900), "Rat"), ((900, 200), "Rat")] )]
dRoom[(1,1,1,1)] = [('Entry', [1,1,1,1], 0, 0, [((500, 200), "Rat"), ((100, 100), "Rat")] )]

#WALKERS DEF

def equal(i,j,pas, stage,n):

    prob = [1/4,1/4,1/4,1/4] #définition des probas
    if i == n-1 and j == n-1:
        prob = [1/2, 1/2, 0,0]
    elif i == 0 and j == n-1:
        prob = [1/2, 0, 0, 1/2]
    elif i == n-1 and j == 0:
        prob = [0, 1/2, 1/2, 0]
    elif i == 0 and j == 0:
        prob = [0, 0, 1/2, 1/2]
    elif j==0:
        prob = [0, 1/3, 1/3, 1/3]
    elif j==n-1:
        prob = [1/3, 1/3, 0, 1/3]
    elif i==0:
        prob = [1/3, 0, 1/3, 1/3]
    elif i==n-1:
        prob = [1/3, 1/3, 1/3, 0]

    #Calcul de la direction
    x = rd.random()
    if x < prob[0]:
        return 0,-1
    if x >= prob[0] and x < prob[1] + prob[0]:
        return -1,0
    if x >= prob[0] + prob[1] and x < prob[1] + prob[0] + prob[2]:
        return 0,1
    if x >= sum(prob)-prob[3]:
        return 1,0

def ex_basic(i,j,pas,stage,n):
    if pas >= 6:
        return False
    return True


Biomes = dict() #BIOMES

Biomes["Green"] = [(n // 2, n // 2, equal, ex_basic, 0), (n // 2, n // 2, equal, ex_basic, 0)]
