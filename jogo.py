import pygame
import random
import sys

# Inicializa o pygame
pygame.init()

# Configurações da janela
LARGURA = 650
ALTURA = 370
TAMANHO_CARTA = 130
MARGEM = 20
LINHAS = 2
COLUNAS = 4

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
AZUL = (100, 149, 237)
VERDE = (34, 139, 34)
VERMELHO = (220, 20, 60)
AMARELO = (255, 215, 0)  

# Fontes
fonte = pygame.font.SysFont(None, 60)
fonte_titulo = pygame.font.SysFont(None, 48)

# Cria a lista de cartas (pares)
cartas = ['/', '/', '"', '"', '?', '?', '{', '{']
random.shuffle(cartas)
tabuleiro = [cartas[i*COLUNAS:(i+1)*COLUNAS] for i in range(LINHAS)]
revelado = [[False]*COLUNAS for _ in range(LINHAS)]

# Função para desenhar o tabuleiro
def desenhar_tabuleiro(tela, revelado, tabuleiro):
    tela.fill(AMARELO)
    # Desenha o título centralizado no topo
    texto_titulo = fonte_titulo.render("Jogo da Memória", True, VERMELHO)
    texto_titulo_rect = texto_titulo.get_rect(center=(LARGURA//2, 30))
    tela.blit(texto_titulo, texto_titulo_rect)
    # Desenha as cartas
    for i in range(LINHAS):
        for j in range(COLUNAS):
            x = MARGEM + j * (TAMANHO_CARTA + MARGEM)
            y = 60 + MARGEM + i * (TAMANHO_CARTA + MARGEM)  # Ajusta para baixo por causa do título
            rect = pygame.Rect(x, y, TAMANHO_CARTA, TAMANHO_CARTA)
            if revelado[i][j]:
                pygame.draw.rect(tela, VERMELHO, rect)
                texto = fonte.render(tabuleiro[i][j], True, PRETO)
                texto_rect = texto.get_rect(center=rect.center)
                tela.blit(texto, texto_rect)
            else:
                pygame.draw.rect(tela, AZUL, rect)
                pygame.draw.rect(tela, VERMELHO, rect, 5)
    pygame.display.flip()

def posicao_carta(pos):
    x, y = pos
    y -= 60  # Ajusta para compensar o título
    for i in range(LINHAS):
        for j in range(COLUNAS):
            cx = MARGEM + j * (TAMANHO_CARTA + MARGEM)
            cy = MARGEM + i * (TAMANHO_CARTA + MARGEM)
            rect = pygame.Rect(cx, cy, TAMANHO_CARTA, TAMANHO_CARTA)
            if rect.collidepoint(x, y):
                return i, j
    return None, None

def main():
    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("Jogo da Memória - Ensino Médio")
    clock = pygame.time.Clock()
    pares = 0
    primeira = None
    segunda = None
    esperando = False
    tempo_espera = 0

    while True:
        desenhar_tabuleiro(tela, revelado, tabuleiro)
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.MOUSEBUTTONDOWN and not esperando:
                i, j = posicao_carta(evento.pos)
                if i is not None and not revelado[i][j]:
                    if not primeira:
                        primeira = (i, j)
                        revelado[i][j] = True
                    elif not segunda and (i, j) != primeira:
                        segunda = (i, j)
                        revelado[i][j] = True
                        esperando = True
                        tempo_espera = pygame.time.get_ticks()

        if esperando:
            if pygame.time.get_ticks() - tempo_espera > 1000:
                i1, j1 = primeira
                i2, j2 = segunda
                if tabuleiro[i1][j1] == tabuleiro[i2][j2]:
                    pares += 1
                else:
                    revelado[i1][j1] = False
                    revelado[i2][j2] = False
                primeira = None
                segunda = None
                esperando = False

        if pares == 4:
            tela.fill(PRETO)
            texto = fonte.render("Parabéns! Você venceu!", True, BRANCO)
            texto_rect = texto.get_rect(center=(LARGURA//2, ALTURA//2))
            tela.blit(texto, texto_rect)
            pygame.display.flip()
            pygame.time.wait(3000)
            break

        clock.tick(30)

if __name__ == "__main__":
    main()