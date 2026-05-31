import pygame
import random
import time

# INICIALIZAÇÃO
pygame.init()

# CONFIGURAÇÕES DE TELA
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("A Invasão do Império")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)
font_grande = pygame.font.SysFont(None, 80)

# ESTADOS DO JOGO
MENU = 0
JOGANDO = 1
GAME_OVER = 2
estado_atual = MENU
resultado_final = "" # Vai guardar "Victory!" ou "Game Over"

# DIFICULDADE
FACIL = 1
NORMAL = 2
DIFICIL = 3
dificuldade_atual = NORMAL

# CARREGAMENTO DE ASSETS
background_img = pygame.image.load("assets/background.png").convert()
background_img = pygame.transform.scale(background_img, (WIDTH, HEIGHT))

bullet_img = pygame.image.load("assets/laser.png").convert_alpha()
bullet_img = pygame.transform.scale(bullet_img, (15, 30))

player_img = pygame.image.load("assets/player.png").convert_alpha()
player_img = pygame.transform.scale(player_img, (60, 60))

vader_img = pygame.image.load("assets/vader.png").convert_alpha()
vader_img = pygame.transform.scale(vader_img, (120, 120))

enemy_img = pygame.image.load("assets/stormtrooper.png").convert_alpha()
enemy_img = pygame.transform.scale(enemy_img, (40, 40))

# CONFIGURAÇÕES DO JOGADOR
player = pygame.Rect(400, 500, 50, 50)
player_speed = 6
PLAYER_MAX_LIFE = 3
player_life = PLAYER_MAX_LIFE

# CONFIGURAÇÕES DO BOSS (VADER)
vader_rect = pygame.Rect(350, 50, 100, 100)
VADER_MAX_LIFE = 20
vader_life = VADER_MAX_LIFE
vader_active = False
vader_direction = 1

# LISTAS E CONTROLE
bullets = []
enemies = []
bactas = []
score = 0
start_time = 0

# FUNÇÕES DE INTERFACE
def draw_health_bar(surface, x, y, current_life, max_life, width, height, color_foreground):
    if current_life < 0: current_life = 0
    pygame.draw.rect(surface, (100, 0, 0), (x, y, width, height))
    fill = (current_life / max_life) * width
    pygame.draw.rect(surface, color_foreground, (x, y, fill, height))
    pygame.draw.rect(surface, (255, 255, 255), (x, y, width, height), 2)

def draw_hud():
    elapsed = int(time.time() - start_time)
    score_text = font.render(f"Score: {score}  Tempo: {elapsed}s", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

def draw_menu():
    screen.blit(background_img, (0, 0))
    
    titulo = font_grande.render("A INVASÃO DO IMPÉRIO", True, (255, 255, 0))
    screen.blit(titulo, (WIDTH//2 - titulo.get_width()//2, 100))

    btn_iniciar = pygame.Rect(WIDTH//2 - 100, 250, 200, 50)
    btn_facil = pygame.Rect(WIDTH//2 - 150, 350, 80, 40)
    btn_normal = pygame.Rect(WIDTH//2 - 40, 350, 80, 40)
    btn_dificil = pygame.Rect(WIDTH//2 + 70, 350, 80, 40)

    pygame.draw.rect(screen, (0, 200, 0), btn_iniciar)
    pygame.draw.rect(screen, (0, 0, 255) if dificuldade_atual == FACIL else (100, 100, 100), btn_facil)
    pygame.draw.rect(screen, (0, 0, 255) if dificuldade_atual == NORMAL else (100, 100, 100), btn_normal)
    pygame.draw.rect(screen, (0, 0, 255) if dificuldade_atual == DIFICIL else (100, 100, 100), btn_dificil)

    screen.blit(font.render("INICIAR", True, (255, 255, 255)), (btn_iniciar.x + 55, btn_iniciar.y + 15))
    screen.blit(font.render("Fácil", True, (255, 255, 255)), (btn_facil.x + 15, btn_facil.y + 10))
    screen.blit(font.render("Normal", True, (255, 255, 255)), (btn_normal.x + 5, btn_normal.y + 10))
    screen.blit(font.render("Difícil", True, (255, 255, 255)), (btn_dificil.x + 10, btn_dificil.y + 10))

    return btn_iniciar, btn_facil, btn_normal, btn_dificil

def draw_game_over_screen():
    # Desenha um fundo semi-transparente escuro por cima do jogo que ficou congelado
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(150)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    # Define a cor do texto baseado no resultado
    cor_texto = (0, 255, 0) if resultado_final == "Victory!" else (255, 0, 0)
    
    # Renderiza o texto principal
    texto_fim = font_grande.render(resultado_final, True, cor_texto)
    screen.blit(texto_fim, (WIDTH//2 - texto_fim.get_width()//2, HEIGHT//2 - 50))
    
    # Subtexto para fechar
    sub_texto = font.render("Pressione fechar para sair do jogo", True, (255, 255, 255))
    screen.blit(sub_texto, (WIDTH//2 - sub_texto.get_width()//2, HEIGHT//2 + 30))

# LOOP PRINCIPAL
running = True
while running:
    clock.tick(60)

    if estado_atual == MENU:
        rect_iniciar, rect_facil, rect_normal, rect_dificil = draw_menu()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if rect_iniciar.collidepoint(event.pos):
                    estado_atual = JOGANDO
                    start_time = time.time()
                if rect_facil.collidepoint(event.pos): dificuldade_atual = FACIL
                if rect_normal.collidepoint(event.pos): dificuldade_atual = NORMAL
                if rect_dificil.collidepoint(event.pos): dificuldade_atual = DIFICIL

    elif estado_atual == JOGANDO:
        screen.blit(background_img, (0, 0))

        # EVENTOS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bullets.append(pygame.Rect(player.centerx - 7, player.top, 15, 30))

        # MOVIMENTAÇÃO PLAYER
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left > 0: player.x -= player_speed
        if keys[pygame.K_RIGHT] and player.right < WIDTH: player.x += player_speed
        if keys[pygame.K_UP] and player.top > 0: player.y -= player_speed
        if keys[pygame.K_DOWN] and player.bottom < HEIGHT: player.y += player_speed

        # LÓGICA DO BOSS (VADER)
        if score >= 200:
            vader_active = True

        if vader_active:
            vader_rect.x += (2 + dificuldade_atual) * vader_direction
            if vader_rect.right >= WIDTH or vader_rect.left <= 0:
                vader_direction *= -1
            screen.blit(vader_img, (vader_rect.x, vader_rect.y))
            vader_label = font.render("DARTH VADER", True, (255, 0, 0))
            screen.blit(vader_label, (WIDTH//2 - 60, 10))
            draw_health_bar(screen, WIDTH//2 - 150, 35, vader_life, VADER_MAX_LIFE, 300, 20, (255, 0, 0))

        # SPAWN E MOVIMENTO DE INIMIGOS
        spawn_rate = 40 // dificuldade_atual
        if not vader_active and random.randint(1, spawn_rate) == 1:
            enemies.append(pygame.Rect(random.randint(0, WIDTH-40), -40, 40, 40))

        velocidade_inimigo = 2 + (dificuldade_atual * 1.5)
        for enemy in enemies[:]:
            enemy.y += velocidade_inimigo
            if enemy.colliderect(player):
                player_life -= 1
                enemies.remove(enemy)
            elif enemy.top > HEIGHT:
                enemies.remove(enemy)

        # MOVIMENTO TIROS E COLISÕES
        for bullet in bullets[:]:
            bullet.y -= 10
            if bullet.bottom < 0:
                bullets.remove(bullet)
                continue

            hit = False
            if vader_active and bullet.colliderect(vader_rect):
                vader_life -= 1
                bullets.remove(bullet)
                hit = True
            
            if not hit:
                for enemy in enemies[:]:
                    if bullet.colliderect(enemy):
                        score += 10
                        enemies.remove(enemy)
                        bullets.remove(bullet)
                        if random.random() < 0.2:
                            bactas.append(pygame.Rect(enemy.x, enemy.y, 20, 20))
                        break

        # ITEM DE CURA
        for b in bactas[:]:
            b.y += 3
            if b.colliderect(player):
                if player_life < PLAYER_MAX_LIFE: player_life += 1
                bactas.remove(b)
            elif b.top > HEIGHT:
                bactas.remove(b)

        # DESENHOS JOGANDO
        for bullet in bullets: screen.blit(bullet_img, (bullet.x, bullet.y))
        for enemy in enemies: screen.blit(enemy_img, (enemy.x, enemy.y))
        for b in bactas: pygame.draw.rect(screen, (0, 200, 255), b)

        screen.blit(player_img, (player.x, player.y))
        draw_health_bar(screen, player.x, player.y - 15, player_life, PLAYER_MAX_LIFE, 60, 8, (0, 255, 0))
        draw_hud()

        # CONDIÇÕES DE FIM DE JOGO (Em vez de fechar, mudam para o estado GAME_OVER)
        if vader_life <= 0:
            resultado_final = "Victory!"
            estado_atual = GAME_OVER

        if player_life <= 0:
            resultado_final = "Game Over"
            estado_atual = GAME_OVER

    elif estado_atual == GAME_OVER:
        # Mantém o cenário do jogo desenhado por baixo e joga a tela de fim por cima
        draw_game_over_screen()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.display.update()

pygame.quit()