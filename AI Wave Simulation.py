import pygame
import math

# Inicialização
pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
running = True
t = 0

# Loop principal
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Desenha vários círculos formando uma onda senoidal
    for x in range(0, 600, 5):
        y = 200 + 50 * math.sin(0.05 * x + t)
        pygame.draw.circle(screen, (255, 255, 255), (x, int(y)), 3)

    t += 0.2
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
