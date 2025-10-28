from sets import *

WIDTH = 960
HEIGHT = 640
TITLE = "KINGS AND PIGS"

# Geral
GRAVITY = 0.5
JUMP_STRENGTH = -10

BLOCK = 32
FLOOR_HEIGHT = BLOCK * 3
FLOATFIX = 3
PLAYERBOTTOMOFFSET = 0

# Enemies
PIG_SPEED = 2
PIG_WALK_RANGE = BLOCK * 5
EXPLOSION_RADIUS = BLOCK * 2
EXPLOSION_TIME = 60

# Estado do jogo
game_state = 'menu'
mouse_pos = (0, 0)

# Atores
DOOR_X = WIDTH - 150 # Define o destino da Porta
KING_ENTRY_X = DOOR_X + 25
WALK_SPEED = 2 # Velocidade do Rei
animation_stage = 'walking' # 'walking' > 'open' > 'done'
door_frame = 0 # Contador pro Frame da porta
door_frame_index = 0 # Animação da Porta


# Cores
BUTTON_COLOR = (139, 69, 19) # Marrom Escuro
BUTTON_COLOR_PRESSED = (160, 82, 45) # Marrom Médio
BUTTON_HOVER = (205, 133, 63) # Marrom Claro
TEXT_COLOR = (255, 255, 224) # Amarelo Claro
BORDER_COLOR = (0, 0, 0) # Preto

# Botoes do menu
buttons = [
    {"label": "JOGAR", "rect": Rect((300, 250), (200,50)), "action": "start", "color": BUTTON_COLOR},
    {"label": "Creditos", "rect": Rect((300, 320), (200, 50),), "action": "credits", "color": BUTTON_COLOR},
    {"label": "Sair", "rect": Rect((300, 390), (200, 50)), "action": "exit", "color": BUTTON_COLOR},
]

