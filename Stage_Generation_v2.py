from Class import *
import random as rd
from Rooms import Biomes
from Rooms import dRoom

class Walker:
    def __init__(self, i, j, p, ex, pas ):
        self.i = i
        self.j = j
        self.p = p
        self.ex = ex
        self.pas = pas

def tuple_sum(t1, t2):
   return tuple(a + b for a, b in zip(t1, t2))

Entry = ('Entry', [1,1,1,1], 0, 0, [((500, 500), "rat"), ((100, 100), "rat")] )


def gen_level(n, type):
    Walkers = [Walker(*x) for x in Biomes[type]]
    stage = [[[0,0,0,0] for j in range(n)] for i in range(n)]
    for w in Walkers:
        while w.ex(w.i, w.j, w.pas, stage,n):
            w.pas += 1
            di,dj = w.p(w.i, w.j, w.pas,stage,n)
            nv_i,nv_j = tuple_sum((w.i, w.j) , (di,dj))
            if di == 1:
                stage[w.i][w.j][3] = 1
                stage[nv_i][nv_j][1] = 1
            if di == -1:
                stage[w.i][w.j][1] = 1
                stage[nv_i][nv_j][3] = 1
            if dj == 1:
                stage[w.i][w.j][2] = 1
                stage[nv_i][nv_j][0] = 1
            if dj == -1:
                stage[w.i][w.j][0] = 1
                stage[nv_i][nv_j][2] = 1
            w.i, w.j = nv_i, nv_j
    for i in range(n):
        for j in range(n):
            if stage[i][j] != [0,0,0,0]:
                stage[i][j] = Room(*rd.choice(dRoom[tuple(stage[i][j])]))
    return stage

print(gen_level(5, "Green"))
