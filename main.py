import pygame, random

pygame.init()
screen= pygame.display.set_mode((500,400))
clock= pygame.time.Clock()

colours= [pygame.Color("white"), pygame.Color("magenta"), pygame.Color("orange"), pygame.Color("yellow")]
bg_colours= [pygame.Color("blue"), pygame.Color("darkblue"), pygame.Color("lightblue")]

x, y = 100,100
dx, dy = 3,3
sprite_colour= random.choice(colours)
bg= random.choice(bg_colours)

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    x += dx
    y += dy

    if x <= 0 or x >= 470:
        dx = -dx
        sprite_colour= random.choice(colours)
        bg= random.choice(bg_colours)

    if y <= 0 or y >= 380:
        dy = -dy
        sprite_colour= random.choice(colours)
        bg= random.choice(bg_colours)

    screen.fill(bg)
    pygame.draw.rect(screen, sprite_colour, (x,y,30,20))
    pygame.display.update()
    clock.tick(60)

pygame.quit()