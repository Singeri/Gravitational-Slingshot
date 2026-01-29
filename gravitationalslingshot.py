import pygame
import math


pygame.init()


window = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Gravitational slingshot")

window.fill((0, 0, 0))

clock = pygame.time.Clock()
fps_limit = 60



#position of the planet
planet_x, planet_y = 400, 400
#initial position of the rocket
posx, posy = 600, 600

#velocity of the rocket
velx, vely = -3, -1

#gravity constant (Not the real world gravity, feel free to tune it to fit your needs)
Gravity = 0.25
Mass = 5000

#trail
trail_points = []
max_trail_length = 50


running = True
while running:
    clock.tick(fps_limit)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
      

    #calculating distance
    dx = planet_x - posx
    dy = planet_y - posy
    distance = math.hypot(dx, dy)

    #stopping rocket if it touches the planet
    if distance <= 56:
        velx = 0
        vely = 0
        if distance != 0:
            posx = planet_x - (dx / distance) * 56
            posy = planet_y - (dy / distance) * 56
    else:
        #calculating gravitational force and direction towards the planet
        force = Gravity * Mass / (distance * distance)
        nx = dx / distance
        ny = dy / distance

        velx += nx * force
        vely += ny * force

    posx += velx
    posy += vely

    trail_points.append((int(posx), int(posy)))

    if len(trail_points) > max_trail_length:
        trail_points.pop(0)


    window.fill((0, 0, 0))
    if len(trail_points) > 2:
        pygame.draw.lines(window, (100, 100, 100), False, trail_points, 2)
    pygame.draw.circle(window, (255, 0, 0), (int(posx), int(posy)), 6)
    pygame.draw.circle(window, (255, 255, 255), (400, 400), 50)

    pygame.display.update()


pygame.quit()


