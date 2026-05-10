from Class import *
import random

Entry = ('Entry', [1,1,1,1], 0, 0, [((50, 50), "rat"), ((100, 100), "rat")] )

dRoom = dict()

dRoom[(1,1,1,1)] = ('Entry', [1,1,1,1], 0, 0, [((50, 50), "rat"), ((100, 100), "rat")] )


def gen_level(n):
    stage_init = [[0 for j in range(2*n+1)] for i in range(2+1)]
    stage_init[n//2][n//2] = Room(*Entry)
    pointer_init = [(n//2 +1 , n//2, [1,0,0,0]), ]
    def choose_room(doors):
        all = []
        def prochain(doors, k):
            for i in range(k,4):
                if doors[i] ==0:
                    return i
            return 4
        def gen_room(doors,i):
            all.append(doors)
            j = prochain(doors,i)
            if j == 4:
                return ()
            doors1 = doors.copy()
            doors2 = doors.copy()
            doors2[j] = 1
            gen_room(doors1,j+1)
            gen_room(doors2,j+1)
        gen_room(doors, 0)
        possible_room = []
        for u in all:
            possible_room = possible_room @ dRoom[tuple(u)]
        return random.choice(possible_room)

    def aux(pointer, stage):
        i,j, doors = random.choice(pointer)
        choice = choose_room(doors)

        def update_pointer(i,j, stage):



        while choice is None :
            pointer.remove((i,j, doors))
            i,j, doors = random.choice(pointer)
            choice = choose_room(doors)
        pointer.remove((i,j, doors))
        stage[i][j] = Room(*choice)
        nv_pointer = [stage[i][j].enter]
        if stage[i+1][j] == 0 and stage[i][j].enter[3]==1:
            nv_pointer.append(i + 1, j, [1,, , ])
