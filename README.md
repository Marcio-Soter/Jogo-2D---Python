# A Invasão do Império: O Despertar do Guardião

## 1. Introdução

Este projeto foi desenvolvido como parte da disciplina de Programação em Python, com o objetivo de aplicar conceitos de programação estruturada no desenvolvimento de um sistema interativo em tempo real.

O trabalho consiste na criação de um jogo 2D utilizando a biblioteca Pygame, inspirado em mecânicas clássicas do gênero "shoot 'em up", como o jogo Space Invaders.

---

## 2. Objetivo

Desenvolver um protótipo jogável no qual o jogador controla um personagem responsável por defender um planeta contra ondas de inimigos, implementando funcionalidades como movimentação, colisão, pontuação e progressão de dificuldade.

---

## 3. Tecnologias Utilizadas

* Linguagem: Python
* Biblioteca gráfica: Pygame

---

## 4. Estrutura Geral do Sistema

O jogo foi desenvolvido em um único arquivo principal (`main.py`), organizado de forma modular por meio da utilização de funções e separação lógica de responsabilidades.

O funcionamento do sistema baseia-se em um loop principal (game loop), responsável por:

* Capturar eventos do usuário
* Atualizar o estado dos objetos do jogo
* Verificar colisões
* Renderizar os elementos na tela

---

## 5. Componentes do Jogo

### 5.1 Jogador

O jogador é representado por um objeto retangular (`pygame.Rect`) utilizado para controle de colisões, e por uma imagem para exibição visual.

Funcionalidades:

* Movimentação em quatro direções (teclas direcionais)
* Disparo de projéteis (tecla espaço)
* Sistema de vida (inicia com 3 pontos)

---

### 5.2 Sistema de Tiros

Os tiros são gerenciados por meio de uma lista dinâmica.

Características:

* Movimentação vertical ascendente
* Remoção automática ao sair da tela
* Detecção de colisão com inimigos

---

### 5.3 Inimigos

Os inimigos (Stormtroopers) são gerados de forma aleatória no topo da tela.

Comportamento:

* Movimento contínuo em direção ao jogador
* Interação com o jogador por meio de colisão
* Concessão de pontos ao serem eliminados

---

### 5.4 Sistema de Colisão

A detecção de colisão é realizada por meio do método `colliderect()`, permitindo identificar interações entre:

* Tiros e inimigos
* Inimigos e jogador
* Itens e jogador

---

### 5.5 Sistema de Pontuação

* Cada inimigo derrotado concede 10 pontos
* Ao atingir 200 pontos, ocorre a transição para o modo de chefe (boss)

---

### 5.6 Boss (Darth Vader)

Após atingir a pontuação necessária, o personagem Darth Vader é ativado como chefe final.

Características:

* Possui múltiplos pontos de vida
* Requer diversos ataques para ser derrotado
* Ao ser eliminado, o jogador vence o jogo

---

### 5.7 Sistema de Vida e Itens (Bacta)

* O jogador inicia com 3 pontos de vida
* Existe uma probabilidade de inimigos deixarem itens de cura (bacta)
* Ao coletar bacta, o jogador recupera 1 ponto de vida

---

### 5.8 Interface do Usuário (HUD)

A interface exibe informações em tempo real:

* Pontuação (Score)
* Vida do jogador
* Tempo de jogo

---

## 6. Estrutura de Arquivos

* `main.py`: implementação principal do jogo
* `assets/`: diretório contendo imagens utilizadas (player, inimigos, fundo, etc.)

---

## 7. Execução do Projeto

Para executar o jogo, siga os passos abaixo:

1. Instalar o Python (versão 3.11 recomendada)
2. Instalar a biblioteca Pygame:

   ```
   pip install pygame
   ```
3. Executar o arquivo principal:

   ```
   py -3.11 main.py
   ```

---

## 8. Decisões de Implementação

Durante o desenvolvimento, foram adotadas as seguintes decisões:

* Utilização de listas para gerenciamento dinâmico de objetos (tiros, inimigos e itens)
* Uso de `pygame.Rect` para simplificar o sistema de colisões
* Estrutura baseada em loop contínuo para simulação em tempo real
* Organização do código por blocos funcionais, visando maior legibilidade

---

## 9. Considerações Finais

O projeto atendeu aos requisitos propostos, permitindo a implementação de um jogo funcional com mecânicas básicas de interação, pontuação e progressão.

A utilização da biblioteca Pygame possibilitou a construção de uma interface gráfica simples, porém eficiente para os objetivos do trabalho.

---

=============================================================================================


## 10. Análise de Trechos do Código

### 10.1 Loop Principal do Jogo

```python
while running:
    clock.tick(60)
```

O loop principal é responsável por manter o jogo em execução contínua.
A função `clock.tick(60)` limita o jogo a 60 frames por segundo, garantindo estabilidade na execução.

---

### 10.2 Movimento do Jogador

```python
keys = pygame.key.get_pressed()

if keys[pygame.K_LEFT]: player.x -= player_speed
if keys[pygame.K_RIGHT]: player.x += player_speed
if keys[pygame.K_UP]: player.y -= player_speed
if keys[pygame.K_DOWN]: player.y += player_speed
```

Esse trecho permite a movimentação do jogador em quatro direções utilizando o teclado.
A função `get_pressed()` detecta teclas pressionadas continuamente.

---

### 10.3 Sistema de Disparo

```python
if event.type == pygame.KEYDOWN:
    if event.key == pygame.K_SPACE:
        bullets.append(pygame.Rect(player.x+20, player.y, 10, 20))
```

Ao pressionar a tecla espaço, um novo projétil é criado e adicionado à lista de tiros, permitindo múltiplos disparos simultâneos.

---

### 10.4 Movimento dos Tiros

```python
for bullet in bullets[:]:
    bullet.y -= 7
    if bullet.y < 0:
        bullets.remove(bullet)
```

Os tiros se deslocam para cima da tela.
Quando saem da área visível, são removidos para evitar consumo desnecessário de memória.

---

### 10.5 Geração de Inimigos

```python
if not vader_active and random.randint(1, 30) == 1:
    enemies.append(pygame.Rect(random.randint(0,750), 0, 40, 40))
```

Os inimigos são gerados aleatoriamente no topo da tela.
A condição evita geração de inimigos quando o boss está ativo.

---

### 10.6 Sistema de Colisão

```python
if bullet.colliderect(enemy):
    bullets.remove(bullet)
    enemies.remove(enemy)
    score += 10
```

O método `colliderect()` verifica se dois objetos colidiram.
Ao detectar colisão entre tiro e inimigo, ambos são removidos e a pontuação é incrementada.

---

### 10.7 Sistema de Vida e Bacta

```python
if random.random() < 0.2:
    bactas.append(pygame.Rect(enemy.x, enemy.y, 20, 20))
```

Após derrotar um inimigo, existe uma probabilidade de gerar um item de cura (bacta), incentivando a sobrevivência do jogador.

---

### 10.8 Sistema do Boss (Darth Vader)

```python
if score >= 200:
    vader_active = True
```

O boss é ativado quando o jogador atinge determinada pontuação, alterando a dinâmica do jogo.

```python
if bullet.colliderect(vader):
    bullets.remove(bullet)
    vader_life -= 1
```

O Darth Vader possui múltiplos pontos de vida, exigindo vários ataques para ser derrotado.

---

### 10.9 Interface (HUD)

```python
text = font.render(f"Score: {score}  Vida: {player_life}  Tempo: {elapsed}s", True, (255,255,255))
screen.blit(text, (10,10))
```

A HUD exibe informações essenciais ao jogador, como pontuação, vida e tempo de jogo em tempo real.

---
