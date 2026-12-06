import pygame

pygame.init()
clock = pygame.time.Clock()
screen= pygame.display.set_mode((400,300))

x = 50
running = True

while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    x += 1
if x > 400:
    x = 0

    screen.fill((0, 0, 0))
    pygame.draw.circle(screen, (255, 0, 0), (x, 150), 20)
    pygame.display.update()
clock.tick(60)
pygame.quit()