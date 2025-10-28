from sets import *
import level1 as lv1
from config import *

level_actors =[]
level_is_setup = False 

# Armazenamento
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

# Animações do rei
kingidle = [
    'reiidle/reiidle00',
    'reiidle/reiidle01',
    'reiidle/reiidle02',
    'reiidle/reiidle03',
    'reiidle/reiidle04',
    'reiidle/reiidle05',
    'reiidle/reiidle06',
    'reiidle/reiidle07',
    'reiidle/reiidle08',
    'reiidle/reiidle09',
    'reiidle/reiidle10',
]
kingwalk = [
    'reirun/reirun00',
    'reirun/reirun01',
    'reirun/reirun02',
    'reirun/reirun03',
    'reirun/reirun04',
    'reirun/reirun05',
    'reirun/reirun06',
    'reirun/reirun07',
]
doorin = [
    'doorin/doorin00',
    'doorin/doorin01',
    'doorin/doorin02',
    'doorin/doorin03',
    'doorin/doorin04',
    'doorin/doorin05',
    'doorin/doorin06',
    'doorin/doorin07',
    ]
# Animações da porta
dooropen = [
    'dooropen/dooropen00',
    'dooropen/dooropen01',
    'dooropen/dooropen02',
    'dooropen/dooropen03',
    'dooropen/dooropen04',
    ]
doorclose = [
    'doorclosing/doorclosing00',
    'doorclosing/doorclosing01',
    'doorclosing/doorclosing02',
    ]

# Titulo
gametitle = Actor("title")
gametitle.center = (WIDTH // 2, 165)
# Fundo
menubgactor = Actor("intro")
menubgactor.center = (WIDTH // 2, HEIGHT // 2)
# Rei
playermenu = Actor(kingidle[0])
playermenu.bottomleft = (100, HEIGHT - (3 * 32) + 13)
# Porta
doormenu = Actor("dooridle")
# Posição da Porta
doormenu.bottomright = (DOOR_X, HEIGHT - (3 * 32) + 1.5)


def draw():
    screen.clear()
    
    # Titulo do jogo
    if game_state == 'menu' or game_state == 'introanimation':
        # Fundo do menu
        menubgactor.draw()
        # Desenhar a Porta
        doormenu.draw()
        doormenu.scale = 1
        # Desenhar o rei no menu
        playermenu.draw()
        # Desenhar o titulo do jogo
        gametitle.draw()
        gametitle.scale = 5
    
        

        # Criar botoes
        if game_state == 'menu':
            for button in buttons:
                r = button["rect"] # Retangulo do botao
        
                # Efeito Pixel
                # Borda do botao
                bordavertical = Rect((r.x + 2, r.y), (r.width - 4, r.height))
                bordahorizontal = Rect((r.x, r.y + 2), (r.width, r.height - 4))

                # Desenhando a borda
                screen.draw.filled_rect(bordavertical, BORDER_COLOR)
                screen.draw.filled_rect(bordahorizontal, BORDER_COLOR)

                # Diminuir o retangulo para criar a borda -1 pixel
                rinner = Rect((r.x + 3, r.y + 3), (r.width - 6, r.height - 6))

                # Recalcular o retangulo interno
                innerrecthorizontal = Rect(rinner.x + 2, rinner.y, rinner.width - 4, rinner.height)
                innerrectvertical = Rect(rinner.x, rinner.y + 2, rinner.width, rinner.height - 4)

                # Retangulo interno do botao
                # Retangulo estreito
                rectvertical = Rect((rinner.x + 2, r.y), (rinner.width - 4, rinner.height))
    
                # Retangulo mais largo
                recthorizontal = Rect((rinner.x, r.y + 2), (rinner.width, rinner.height - 4))

                # Juntando os Dois
                screen.draw.filled_rect(rectvertical, button["color"])
                screen.draw.filled_rect(recthorizontal, button["color"])

                # Texto do botao
                screen.draw.text(
                    button["label"],
                    center = button["rect"].center,
                    fontsize = 30,
                    color = TEXT_COLOR,
                    owidth = 1,
                    ocolor = BORDER_COLOR
                )
                pass
    
    # Estado de Jogo
    elif game_state == 'playing':
        # Chama o draw do nível
        lv1.level_draw(screen)
            

def on_mouse_down(pos, button):
    global game_state, animation_stage, door_frame_index # Chamando para alterar.
    
    if button == mouse.LEFT and game_state == 'menu':
        for b in buttons: # Define a todos os botões
            if b['rect'].collidepoint(pos):
            
                if b['action'] == 'start':
                    game_state = 'introanimation'
                    print('Iniciar o Jogo')
                    
                    # Resetar Animação
                    animation_stage = 'walking'
                    door_frame_index = 0
                    
                    print("Iniciando transição")
                    
                elif b['action'] == 'exit':
                    quit()
                
                elif  b['action'] == 'credits':
                    # Mudar para a tela de créditos
                    # game_state = 'credits'
                    pass


def animation():
    global game_state, animation_stage, door_frame_index
    # Rei andando
    if animation_stage == 'walking':
        
        # Andar
        if playermenu.right < KING_ENTRY_X:
            playermenu.x += WALK_SPEED
            # Animar o Andar
            frame = int(time.time() * 15) % len(kingwalk)
            playermenu.image = kingwalk[frame]
        else:
            # O rei chega na porta, transição para o próximo
            playermenu.image = kingidle[0]
            animation_stage = 'opening_door'
            # Inicia o timer aqui
            clock.schedule_interval(advancedoorframe, 0.1)
    
    # Porta Abrindo
    elif animation_stage == 'opening_door':
        # Mantém o rei parado (Gerenciado por advancedoorframe())
        pass
    
    # Rei entrando
    elif animation_stage == 'entering_door':
        pass    
    
    # Porta Fechando
    elif animation_stage == 'closing_door':
        pass
    
    # Transição final
    elif animation_stage == 'finished':
        # Transição fase principal
        game_state = 'playing'
        print("Animação concluída. Iniciando Jogo...")
        
def advancedoorframe():
    global  door_frame_index, animation_stage, game_state
    
    # Checa os Frames
    if door_frame_index < len(dooropen):
        doormenu.image = dooropen[door_frame_index]
        door_frame_index += 1
    else:
        # Porta totalmente aberta
        clock.unschedule(advancedoorframe)
        # Entrar na porta
        door_frame_index = 0 # Reseta para animção doorin
        animation_stage = 'entering_door'
        clock.schedule_interval(advancekingenterframe, 0.1)

def advancedoorcloseframe():
    global door_frame_index, animation_stage, game_state
    
    # Se ainda tem frames pra fechar
    if door_frame_index < len(doorclose):
        doormenu.image = doorclose[door_frame_index]
        door_frame_index += 1
    else:
        # Porta fechada
        clock.unschedule(advancedoorcloseframe)
        animation_stage = 'finished'
        
        # Forçar estado playing.
        game_state = 'playing'
        print('Animação concluída!')
        
        

def advancekingenterframe():
    global  door_frame_index, animation_stage
    
    # Anima o rei
    if door_frame_index < len(doorin):
        playermenu.image = doorin[door_frame_index]
        door_frame_index += 1
    else:
        clock.unschedule(advancekingenterframe)
        playermenu.x = -100 # Move o rei para fora da tela pra simular desaparecimento
        
        # Iniciar Fechar a Porta
        door_frame_index = 0 # Reinicia o indice para doorclose
        animation_stage = 'closing_door'
        clock.schedule_interval(advancedoorcloseframe, 0.1) # Velocidade Fechamento


def update():
    global game_state, level_is_setup, level_actors
    
    if game_state == 'menu':
        # Animação do rei no menu
        frame = int(time.time() * 10) % len(kingidle)
        playermenu.image = kingidle[frame]
        
        # Importa posição do Mouse
        mouse_pos = pg.mouse.get_pos()
        
        # Verificar se o mouse está sobre algum botão
        for button in buttons:
            if button["rect"].collidepoint(mouse_pos):
                button["color"] = BUTTON_HOVER
            else:
                button["color"] = BUTTON_COLOR
        
    elif game_state == 'introanimation':
        animation() # Chama animação

    elif game_state == 'playing':
        # Aqui começa o jogo
        if not level_is_setup:
            screen.clear()
            initial_sprite = kingidle[0]
            level_actors = lv1.setup_level(initial_sprite)
            level_is_setup = True
        
        lv1.level_update(keyboard)



pr.go()
input()