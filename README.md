# Pong

Jogo Pong clássico feito com Python e Pygame. O jogador controla a raquete da esquerda e enfrenta uma IA que controla a raquete da direita.

## Requisitos

- Python 3.x
- Pygame

```bash
pip install pygame
```

## Como jogar

```bash
python main.py
```

- Pressione **ESPAÇO** no menu para iniciar a partida
- Use **↑** e **↓** para mover a raquete
- O primeiro a atingir **10 pontos** vence

## Estrutura do projeto

| Arquivo       | Descrição                                      |
|---------------|-------------------------------------------------|
| `main.py`     | Ponto de entrada da aplicação                   |
| `game.py`     | Classe `Game` — loop principal e orquestração   |
| `menu.py`     | Classe `Menu` — tela inicial                    |
| `ball.py`     | Classe `Ball` — movimento e colisão da bola     |
| `paddle.py`   | Classe `Paddle` — raquete do jogador e da IA    |
| `score.py`    | Classe `ScoreBoard` — controle e exibição do placar |
| `settings.py` | Constantes e configurações do jogo              |

## Configurações (`settings.py`)

| Constante       | Valor padrão | Descrição                     |
|------------------|--------------|-------------------------------|
| `BLACK`          | `(0, 0, 0)`    | Cor de fundo                  |
| `WHITE`          | `(255, 255, 255)` | Cor dos elementos          |
| `WIDTH`          | `800`          | Largura da tela em pixels    |
| `HEIGHT`         | `600`          | Altura da tela em pixels     |
| `FPS`            | `60`           | Frames por segundo           |
| `SPEED`          | `5`            | Velocidade da bola e raquetes |
| `PADDLE_WIDTH`   | `10`           | Largura da raquete           |
| `PADDLE_HEIGHT`  | `60`           | Altura da raquete            |
| `BALL_SIZE`      | `7`            | Raio da bola                 |
| `MAX_SCORE`      | `10`           | Pontuação para vencer        |

## Documentação das classes

### `Ball` (`ball.py`)

Controla a bola do jogo.

**Atributos:**
- `x`, `y` — posição atual da bola na tela
- `vel_x`, `vel_y` — velocidade horizontal e vertical

**Métodos:**

| Método         | Parâmetros | Retorno        | Descrição                                                                 |
|----------------|------------|----------------|---------------------------------------------------------------------------|
| `__init__()`   | —          | —              | Chama `reset()` para posicionar a bola no centro                         |
| `reset()`      | —          | —              | Reposiciona a bola no centro da tela e restaura a velocidade padrão      |
| `move()`       | —          | —              | Atualiza a posição com base na velocidade; inverte `vel_y` ao tocar nas bordas superior/inferior |
| `rect()`       | —          | `pygame.Rect`  | Retorna o retângulo de colisão da bola                                   |
| `draw(screen)` | `screen`   | —              | Desenha a bola como um círculo branco na superfície informada            |

---

### `Paddle` (`paddle.py`)

Controla as raquetes do jogador e da IA.

**Atributos:**
- `x`, `y` — posição atual da raquete na tela

**Métodos:**

| Método              | Parâmetros     | Retorno        | Descrição                                                                 |
|---------------------|----------------|----------------|---------------------------------------------------------------------------|
| `__init__(x, y)`    | `x`, `y`       | —              | Define a posição inicial da raquete                                      |
| `move(direction)`   | `direction`    | —              | Move a raquete verticalmente (`1` = baixo, `-1` = cima), limitando às bordas da tela |
| `rect()`            | —              | `pygame.Rect`  | Retorna o retângulo de colisão da raquete                                |
| `draw(screen)`      | `screen`       | —              | Desenha a raquete como um retângulo branco                               |
| `auto_follow(ball)` | `ball`         | —              | Move a raquete automaticamente para acompanhar a bola (comportamento da IA) |

---

### `ScoreBoard` (`score.py`)

Gerencia e exibe o placar.

**Atributos:**
- `score1`, `score2` — pontuação de cada jogador
- `font` — fonte usada para renderizar o placar

**Métodos:**

| Método             | Parâmetros | Retorno | Descrição                                                  |
|--------------------|------------|---------|------------------------------------------------------------|
| `__init__()`       | —          | —       | Zera o placar e carrega a fonte                            |
| `add_point(player)`| `player`   | —       | Adiciona 1 ponto ao jogador indicado (`1` ou `2`)          |
| `draw(screen)`     | `screen`   | —       | Renderiza o placar centralizado no topo da tela            |

---

### `Menu` (`menu.py`)

Tela inicial com título e instrução piscante.

**Atributos:**
- `screen` — superfície do Pygame
- `font_title` — fonte do título
- `font_blink` — fonte da instrução piscante

**Métodos:**

| Método     | Parâmetros | Retorno | Descrição                                                                       |
|------------|------------|---------|---------------------------------------------------------------------------------|
| `__init__(screen)` | `screen` | — | Recebe a tela e carrega as fontes                                              |
| `show()`   | —          | `bool`  | Exibe o menu; retorna `True` se ESPAÇO foi pressionado, `False` se a janela foi fechada |

---

### `Game` (`game.py`)

Classe principal que orquestra todo o jogo.

**Atributos:**
- `screen` — superfície principal do Pygame
- `clock` — controle de FPS
- `menu` — instância de `Menu`

**Métodos:**

| Método    | Parâmetros | Retorno | Descrição                                                                                          |
|-----------|------------|---------|----------------------------------------------------------------------------------------------------|
| `__init__()` | —       | —       | Inicializa o Pygame, cria a janela, o clock e o menu                                               |
| `play()`  | —          | `bool`  | Executa uma partida: cria raquetes, bola e placar; roda o game loop até alguém vencer ou fechar a janela |
| `run()`   | —          | —       | Loop principal: alterna entre menu e partidas até o jogador sair                                   |
