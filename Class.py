class Player:
    def __init__(self, health, pos, dashing, face, t_dash):
        self.face = face
        self.health = health
        self.xpos = pos[0]
        self.ypos = pos[1]
        self.t_dash = t_dash
        self.dashing = dashing
    def pos(self):
        return self.xpos, self.ypos

class PlayerCd:
    def __init__(self, dash, hit, escape):
        self.dash = dash
        self.hit = hit
        self.escape = escape

class Enemy:
    def __init__(self, name, life, damage, sprite, act, pos):
        self.name = name
        self.life = life
        self.damage = damage
        self.pos = pos
        self.xpos = pos[0]
        self.ypos = pos[1]
        self.sprite = sprite
        self.act = act


class Room:
    def __init__(self, name, enter, biome, rarity, mob):
        self.enter = enter
        self.biome = biome
        self.rarity = rarity
        self.mob = mob
        self.name = name

class Weapon:
    def __init__(self, name, sprite, shoot):
        self.name = name
        self.sprite = sprite
        self.shoot = shoot