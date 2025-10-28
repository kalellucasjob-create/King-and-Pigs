from sets import *
from config import *
from enemies import *

# Listas de Lógica
level_actors = []
level_platforms = []

enemies = []
bombs = []

# Variáveis de Jogador
player_vy = 0
is_jumping = False

animation_counter = 0



# ----- Armazenamento do Level ---

# Define Fundo do Level
lvlbgactor = Actor('level1ass/fundo')
lvlbgactor.center = (WIDTH // 2, HEIGHT // 2)
# Define o chão
flooractor = Actor('level1ass/floor')

# Define Plataforma 3x1
lilplatform = Actor('level1ass/platform')

# Define Plataforma 5x1
midplatform = Actor('level1ass/platform2')

# Define Plataforma 10x1
bigplatform = Actor('level1ass/platform3')


def setup_level(initial_sprite_name):
    global level_actors, level_platforms, player_vy
    
    level_actors = [] # Limpa antes de Adicionar
    level_platforms = []
    
    
    # Criar o player/Rei
    player = Actor(initial_sprite_name)

    player.width = BLOCK
    player.height = BLOCK * 1.5
    
    player.x = 50
    
    y_base = HEIGHT - FLOOR_HEIGHT
    # Posicionar jogador no topo do "chão" inicial
    player.bottom = y_base
    player.x = 50
    
    player_vy = 0
    level_actors.append(player)
    
    OFFSETX = 3
    
    # Plataformas de Colisão
    # Chão
    flooractor.bottomleft = (0, HEIGHT)
    flooractor.width = WIDTH
    flooractor.height = FLOOR_HEIGHT
    flooractor.bottom = HEIGHT
    flooractor.left = 0
    level_platforms.append(flooractor)
    
    # Plataforma Pequena
    lilplatform.width = BLOCK * 2.2
    lilplatform.height = BLOCK * 1
    lilplatform.left += OFFSETX
    
    lilplatform.center = (BLOCK * 5 - 8, BLOCK * 16)
    level_platforms.append(lilplatform)
    
    # Plataforma Média
    midplatform.width = BLOCK * 5
    midplatform.height = BLOCK * 1
    midplatform.left += OFFSETX
    
    midplatform.topleft = ((WIDTH // 2) - (midplatform.width //2), BLOCK * 12)
    level_platforms.append(midplatform)

    
    # Plataforma Grande
    bigplatform.width = BLOCK * 10
    bigplatform.height = BLOCK * 1
    bigplatform.left += OFFSETX
    
    bigplatform.topleft = (BLOCK * 20, BLOCK * 6)
    level_platforms.append(bigplatform)
    
        # Adiciona alguns porcos inimigos
    # Exemplo de instância de um porco
    spawn_y = HEIGHT - FLOOR_HEIGHT - (BLOCK * 1.2)
    pig1 = PigBomber(BLOCK * 10, spawn_y)
    pig2 = PigBomber(BLOCK * 20, spawn_y)
    enemies.extend([pig1, pig2])
    
    print('Nível 1 Carregado!')
    return level_actors

def level_update(keyboard):
    # Logica de física, movimento, etc
    global player_vy,is_jumping, animation_counter

    animation_counter += 1
    
    # Pega o ator
    if not level_actors:
        return
    player = level_actors[0]
    
    
    # Gravidade
    player_vy += GRAVITY
    player.y += player_vy
    
    # Andar (Movimento Horizontal)
    WALK_SPEED = 3
    if keyboard.right:
        player.x += WALK_SPEED
        player.flip_x = False
    elif keyboard.left:
        player.x -= WALK_SPEED
        player.flip_x = True
    
    # Pulo (Movimento Vertical)
    if keyboard.up and not is_jumping:
        player_vy = JUMP_STRENGTH # Pula
        is_jumping = True
    
    # Checar Colisão
    hit_platform = False # Auxiliar
    
    for platform in level_platforms:
        if player.colliderect(platform):
            
            # Se colidir de cima (Cair sobre)
            if player_vy > 0 and player.bottom <= platform.top + player_vy:
                # Queda interrompe e plataforma se torna chão
                player.bottom = platform.top
                player_vy = 0 # Zera o Vertical
                is_jumping = False # Permite pular denovo
                hit_platform = True # Plataforma encontrada
                
            # Se colidir por baixo (Com a cabeça)
            elif player_vy < 0 and player.top >= platform.bottom - abs(player_vy):
                player.top = platform.bottom
                player_vy = 0
    # Determina limite da tela   
    if player.left < 0:
        player.left = 0
    if player.right > WIDTH:
        player.right = WIDTH
        
    # Colidão de Chão Extra (Cair do mapa)
    
    if player.top > HEIGHT:
        player.pos = (50, 50) # Volta pro Início (Morte)
        player_vy = 0
        is_jumping = True # Recomeça caindo
    
    for enemy in enemies:
        enemy.update(player, level_platforms)
        if enemy.bomb:
            bombs.append(enemy.bomb)
            enemy.bomb = None
        # Dano por contato
        if enemy.actor.colliderect(player):
            player.pos =(50, 50)
            player_vy = 0 
            is_jumping = True

    for bomb in bombs:
        bomb.update()
        # Remover bombas usadas
        if bomb.lifetime <= 0:
            bombs.remove(bomb)
        
        # Verificar colisão com o jogador
        elif bomb.exploded and bomb.colliderect(player):
            player.pos = (50,50) # Volta pro Início (Morte)
                
                
                
def level_draw(screen):
    screen.clear()
    
    # Desenha o fundo do nível
    lvlbgactor.draw()
    
    # Desenha as Plataformas e o Chão
    for platform in level_platforms:
        platform.draw()
        
    # Desenha o Rei/Player    
    for actor in level_actors:
        actor.draw()
    
    # Desenhar inimigos
    for enemy in enemies:
        enemy.actor.draw()

    # Desenhar bombas
    for bomb in bombs:
        bomb.actor.draw()