from sets import *
from config import *
pigidle = [
    "pigidle/pigidle00",
    "pigidle/pigidle01",
    "pigidle/pigidle02",
    "pigidle/pigidle03",
    "pigidle/pigidle04",
    "pigidle/pigidle05",
    "pigidle/pigidle06",
    "pigidle/pigidle07",
    "pigidle/pigidle08",
    "pigidle/pigidle09",
]
pigrun = [
    "pigrun/pigrun_00",
    "pigrun/pigrun_01",
    "pigrun/pigrun_02", 
    "pigrun/pigrun_03",
    "pigrun/pigrun_04",
    "pigrun/pigrun_05",
]
piggetbomb = [
    "piggetbomb/piggetbomb00",
    "piggetbomb/piggetbomb01",
    "piggetbomb/piggetbomb02",
]
pgtbomb = [
    "pgtbomb/pgtbomb00",
    "pgtbomb/pgtbomb01",
    "pgtbomb/pgtbomb02",
    "pgtbomb/pgtbomb03",
    "pgtbomb/pgtbomb04",
    ]
bombon = [
    "bombon/bombon_00",
    "bombon/bombon_01",
    "bombon/bombon_02",
    "bombon/bombon_03",
]
boom = [
    "boom/boom00",
    "boom/boom01",
    "boom/boom02",
    "boom/boom03",
    "boom/boom04",
    "boom/boom05",
]
bomboff = [
    "bomboff"
]

class PigBomber:
    def __init__(self, x, y, patrol_range=PIG_WALK_RANGE):
        self.actor = Actor(pigidle[0])
        
        self.actor.width = BLOCK
        self.actor.height = int(BLOCK * 1.2)

        self.actor.x = x
        self.actor.bottom = y

        self.state = 'idle'
        self.start_x = x
        self.direction = 1
        self.patrol_range = patrol_range
        self.bomb = None
        self.throw_cooldown = 120 # 2 segundos @ 60fps
        self.animation_time = 0.0

        self.vy = 0.0
        self.on_ground = True

        self.facing_left = False
        
    def update(self, player, platforms):
        # Atualiza o tempo de animação
        self.animation_time += 1
        
        # Atualiza o cooldown do arremesso
        if self.throw_cooldown > 0:
            self.throw_cooldown -= 1
        
        if not self.on_ground:
            self.vy += GRAVITY
            self.actor.y += self.vy

        self.on_ground = False
        for platform in platforms:
            if self.actor.colliderect(platform):
                if self.vy >= 0:
                    self.actor.bottom = platform.top
                    self.vy = 0
                    self.on_ground = True
                    break

        if self.on_ground:
            if abs(self.actor.x - self.start_x) >= self.patrol_range:
                self.direction *= -1
            self.actor.x += PIG_SPEED * self.direction
            self.facing_left = (self.direction < 0)
            self.actor.flip_x = self.facing_left

        if player.x < self.actor.x:
            self.facing_left = True
        else:
            self.facing_left = False
        self.actor.flip_x = self.facing_left

            
        # Lógica de movimento de patrulha
        if self.state == 'idle':
            # Animação idle
            frame = (int(self.animation_time // 6)) % len(pigidle)
            self.actor.image = pigidle[frame]
            
            # Inicia movimento se o jogador estiver próximo
            if abs(player.x - self.actor.x) < BLOCK * 7:
                self.state = 'running'
                
        elif self.state == 'running':            
            # Animação de corrida
            frame = int((self.animation_time // 4)) % len(pigrun)
            self.actor.image = pigrun[frame]
            
            # Tenta arremessar bomba se estiver perto do jogador
            if self.throw_cooldown <= 0 and abs(player.x - self.actor.x) < BLOCK * 6:
                self.state = 'throwing'
                self.animation_time = 0

                
        elif self.state == 'throwing':
            # Animação de arremesso
            frame = self.animation_time // 8

            if frame < len(piggetbomb):
                self.actor.image = piggetbomb[frame]
            else:
                spawn_x = self.actor.x + (self.direction * self.actor.width)
                spawn_y = self.actor.top + (self.actor.height * 0.3)
                self.bomb = Bomb(spawn_x, spawn_y, self.direction)
                self.throw_cooldown = 180 # 3 segundos @ 60fps
                self.state = 'running'
                self.animation_time = 0
    def colliderect(self, other):
        return self.actor.colliderect(other)

class Bomb:
    def __init__(self, x, y, direction):
        self.actor = Actor(bombon[0])
        self.actor.pos = (x, y)
        # Ajusta velocidade inicial da Bomba
        self.velocity_x = 4 * direction
        self.velocity_y = -8
        self.exploded = False
        self.lifetime = EXPLOSION_TIME
        self.animation_time = 0
        
    def update(self):
        self.animation_time += 1

        if not self.exploded:
            # Física da bomba
            self.velocity_y += GRAVITY
            self.actor.x += self.velocity_x
            self.actor.y += self.velocity_y
            
            frame = (self.animation_time // 6) % len(bombon)
            self.actor.image = bombon[frame]
            
            # Verifica colisão com o chão ou tempo de vida
            if self.actor.bottom >= HEIGHT - FLOOR_HEIGHT:
                self.actor.bottom = HEIGHT - FLOOR_HEIGHT # Ajusta posição para o chão
                self.explode()                
            else:
                # Animação de explosão
                frame = (self.animation_time // 4) % len(boom)
                if frame < len(boom):
                    self.actor.image = boom[frame]
                else:
                    self.lifetime = 0
                
        self.animation_time += 1
        self.lifetime -= 1
        
    def explode(self):
        if not self.exploded:
            self.exploded = True
            self.animation_time = 0
            self.actor.image = boom[0]

    def colliderect(self, other):
        return self.actor.colliderect(other)