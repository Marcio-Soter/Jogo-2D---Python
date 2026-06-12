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
bullet_img = pygame.transform.scale(bullet_img, (55, 30))

enemy_bullet_img = pygame.image.load("assets/laser.png").convert_alpha()
enemy_bullet_img = pygame.transform.scale(enemy_bullet_img, (15, 30)) 
enemy_bullet_img = pygame.transform.flip(enemy_bullet_img, False, True)

player_img = pygame.image.load("assets/player.png").convert_alpha()
player_img = pygame.transform.scale(player_img, (60, 60))

vader_img = pygame.image.load("assets/vader.png").convert_alpha()
vader_img = pygame.transform.scale(vader_img, (120, 120))

enemy_img = pygame.image.load("assets/stormtrooper.png").convert_alpha()
enemy_img = pygame.transform.scale(enemy_img, (40, 40))

bacta_img = pygame.image.load("assets/bacta.png").convert_alpha()
bacta_img = pygame.transform.scale(bacta_img, (60, 60)) 

# CONFIGURAÇÕES DO JOGADOR
player = pygame.Rect(400, 500, 50, 50)
player_speed = 6
PLAYER_MAX_LIFE = 3
player_life = PLAYER_MAX_LIFE

# CONFIGURAÇÕES DO BOSS (VADER)
vader_rect = pygame.Rect(350, 50, 100, 100)
VADER_MAX_LIFE = 5
vader_life = VADER_MAX_LIFE
vader_active = False
vader_direction = 1

# LISTAS E CONTROLE
bullets = []
enemy_bullets = [] 
enemies = []
bactas = []
score = 0
start_time = 0

# FUNÇÃO PARA REINICIAR O JOGO
def reset_game():
    global player_life, vader_life, vader_active, score, start_time
    global bullets, enemy_bullets, enemies, bactas, player
    
    player_life = PLAYER_MAX_LIFE
    vader_life = VADER_MAX_LIFE
    vader_active = False
    score = 0
    start_time = time.time()
    
    bullets.clear()
    enemy_bullets.clear()
    enemies.clear()
    bactas.clear()
    
    # Reposiciona o jogador no centro inferior
    player.x = 400
    player.y = 500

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
    mouse_pos = pygame.mouse.get_pos()
    
    titulo = font_grande.render("A INVASÃO DO IMPÉRIO", True, (255, 255, 0))
    screen.blit(titulo, (WIDTH//2 - titulo.get_width()//2, 100))

    btn_iniciar = pygame.Rect(WIDTH//2 - 100, 250, 200, 50)
    btn_facil = pygame.Rect(WIDTH//2 - 150, 350, 80, 40)
    btn_normal = pygame.Rect(WIDTH//2 - 40, 350, 80, 40)
    btn_dificil = pygame.Rect(WIDTH//2 + 70, 350, 80, 40)

    if btn_iniciar.collidepoint(mouse_pos):
        cor_iniciar = (0, 240, 80)
    else:
        cor_iniciar = (0, 180, 50)
    pygame.draw.rect(screen, cor_iniciar, btn_iniciar, border_radius=8)
    pygame.draw.rect(screen, (255, 255, 255), btn_iniciar, width=1, border_radius=8)

    botoes_dif = [(btn_facil, FACIL, "Fácil"), (btn_normal, NORMAL, "Normal"), (btn_dificil, DIFICIL, "Difícil")]
    for btn, dif_tipo, texto_dif in botoes_dif:
        if btn.collidepoint(mouse_pos):
            cor_fundo = (60, 60, 70)
        else:
            cor_fundo = (40, 40, 45)
            
        pygame.draw.rect(screen, cor_fundo, btn, border_radius=5)
        
        if dificuldade_atual == dif_tipo:
            pygame.draw.rect(screen, (0, 150, 255), btn, width=3, border_radius=5)
        else:
            pygame.draw.rect(screen, (130, 130, 130), btn, width=1, border_radius=5)

    txt_iniciar = font.render("INICIAR", True, (255, 255, 255))
    screen.blit(txt_iniciar, (btn_iniciar.centerx - txt_iniciar.get_width()//2, btn_iniciar.centery - txt_iniciar.get_height()//2))

    txt_facil = font.render("Fácil", True, (255, 255, 255))
    screen.blit(txt_facil, (btn_facil.centerx - txt_facil.get_width()//2, btn_facil.centery - txt_facil.get_height()//2))

    txt_normal = font.render("Normal", True, (255, 255, 255))
    screen.blit(txt_normal, (btn_normal.centerx - txt_normal.get_width()//2, btn_normal.centery - txt_normal.get_height()//2))

    txt_dificil = font.render("Difícil", True, (255, 255, 255))
    screen.blit(txt_dificil, (btn_dificil.centerx - txt_dificil.get_width()//2, btn_dificil.centery - txt_dificil.get_height()//2))

    return btn_iniciar, btn_facil, btn_normal, btn_dificil

def draw_game_over_screen():
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(150)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    mouse_pos = pygame.mouse.get_pos()

    cor_texto = (0, 255, 0) if resultado_final == "Victory!" else (255, 0, 0)
    texto_fim = font_grande.render(resultado_final, True, cor_texto)
    screen.blit(texto_fim, (WIDTH//2 - texto_fim.get_width()//2, HEIGHT//2 - 100))
    
    # Criando o retângulo do botão de RESTART
    btn_restart = pygame.Rect(WIDTH//2 - 100, HEIGHT//2, 200, 50)
    
    # Efeito Hover no botão de Restart
    if btn_restart.collidepoint(mouse_pos):
        cor_btn = (0, 150, 255)
    else:
        cor_btn = (0, 100, 200)
        
    pygame.draw.rect(screen, cor_btn, btn_restart, border_radius=8)
    pygame.draw.rect(screen, (255, 255, 255), btn_restart, width=1, border_radius=8)
    
    txt_restart = font.render("REINICIAR", True, (255, 255, 255))
    screen.blit(txt_restart, (btn_restart.centerx - txt_restart.get_width()//2, btn_restart.centery - txt_restart.get_height()//2))
    
    sub_texto = font.render("Pressione fechar para sair do jogo", True, (150, 150, 150))
    screen.blit(sub_texto, (WIDTH//2 - sub_texto.get_width()//2, HEIGHT//2 + 80))

    return btn_restart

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
            screen.blit(vader_label, (vader_rect.centerx - vader_label.get_width()//2, vader_rect.y - 35))
            draw_health_bar(screen, vader_rect.x, vader_rect.y - 15, vader_life, VADER_MAX_LIFE, 120, 10, (255, 0, 0))

            if random.randint(1, 40) == 1:
                enemy_bullets.append(pygame.Rect(vader_rect.centerx - 7, vader_rect.bottom, 15, 30))

        # SPAWN E MOVIMENTO DE INIMIGOS
        spawn_rate = 40 // dificuldade_atual
        if not vader_active and random.randint(1, spawn_rate) == 1:
            enemies.append(pygame.Rect(random.randint(0, WIDTH-40), -40, 40, 40))

        velocidade_inimigo = 2 + (dificuldade_atual * 1.5)
        for enemy in enemies[:]:
            enemy.y += velocidade_inimigo
            
            if random.randint(1, 100) == 1:
                enemy_bullets.append(pygame.Rect(enemy.centerx - 7, enemy.bottom, 15, 30))

            if enemy.colliderect(player):
                player_life -= 1
                enemies.remove(enemy)
            elif enemy.top > HEIGHT:
                enemies.remove(enemy)

        # MOVIMENTO TIROS JOGADOR E COLISÕES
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
                            bactas.append(pygame.Rect(enemy.x, enemy.y, 60, 60))
                        break

        # MOVIMENTO TIROS DOS INIMIGOS E COLISÃO COM PLAYER
        for e_bullet in enemy_bullets[:]:
            e_bullet.y += 7 
            if e_bullet.top > HEIGHT:
                enemy_bullets.remove(e_bullet)
            elif e_bullet.colliderect(player):
                player_life -= 1 
                enemy_bullets.remove(e_bullet)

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
        for e_bullet in enemy_bullets: screen.blit(enemy_bullet_img, (e_bullet.x, e_bullet.y)) 
        for enemy in enemies: screen.blit(enemy_img, (enemy.x, enemy.y))
        for b in bactas: screen.blit(bacta_img, (b.x, b.y))

        screen.blit(player_img, (player.x, player.y))
        draw_health_bar(screen, player.x, player.y - 15, player_life, PLAYER_MAX_LIFE, 60, 8, (0, 255, 0))
        draw_hud()

        # CONDIÇÕES DE FIM DE JOGO
        if vader_life <= 0:
            resultado_final = "Victory!"
            estado_atual = GAME_OVER

        if player_life <= 0:
            resultado_final = "Game Over"
            estado_atual = GAME_OVER

    elif estado_atual == GAME_OVER:
        rect_restart = draw_game_over_screen()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if rect_restart.collidepoint(event.pos):
                    reset_game()         
                    estado_atual = JOGANDO 

    pygame.display.update()

pygame.quit()