import random

from requests import request, post, get
import pygame

pygame.init()
info = pygame.display.Info()
screen_width = info.current_w
screen_height = info.current_h-60
screen = pygame.display.set_mode((screen_width, screen_height))
clock = pygame.time.Clock()
fps = 60
font1 = pygame.font.Font(None, 72)
size = 35

timer = 30
speed = 10

climate = []
altitude = []
all_regions = []
all_regions_seeds = []

climate_templates = []
for i in range(20):
    color = [50+i*5, 150-(abs(i-10) * 10), 50+(20-i)*5]
    climate_templates.append(tuple(color))

altitude_templates = []
for i in range(10):
    color = ((255-51)*i/10+51, (255-25)*i/10+25, 102*i/10)
    altitude_templates.append(color)
for i in range(10, 0, -1):
    color = (255*i/10, (255-102)*i/10+102, 102*i/10)
    altitude_templates.append(color)
for i in range(5, 0, -1):
    color = (51*i/5, 153*i/5, (255-204)*i/5+204)
    altitude_templates.append(color)

altitude_detailed_templates = []
len_det = 200
for i in range(len_det):
    color = ((255-51)*i/len_det+51, (255-25)*i/len_det+25, 102*i/len_det)
    altitude_detailed_templates.append(color)
for i in range(len_det, 0, -1):
    color = (255*i/len_det, (255-102)*i/len_det+102, 102*i/len_det)
    altitude_detailed_templates.append(color)

# url_server = 'https://badm01.pythonanywhere.com/'


def draw_cell(x, y, color):
    pygame.draw.circle(screen, color, (x, y), 20)


def create_world(pre_seed):
    climate.clear()
    altitude.clear()
    seed = ((pre_seed * 2) ** int(10 / len(str(pre_seed))) + 50 * 2 ** int(50 / len(str(pre_seed)))) ** int(str(100 - len(str(pre_seed)))[0:2])
    if len(str(seed)) < 625:
        while len(str(seed)) < 700:
            seed = seed * 9
    seed = str(seed).replace('000', '')
    c = 0
    ind = int(seed[0]) * 2 + 1
    color = altitude_templates[ind]
    for i in range(25):
        for j in range(25):
            altitude.append(tuple(color))
            c += 1
            last = 0
            if i > 0:
                last = (int(seed[c])-int(seed[c-(i * 25)]))/16
            ind += (int(seed[c])-int(seed[c-1]))/16 + last
            if ind < 0:
                ind = 0
            elif ind > 24:
                ind = 24
            color = altitude_templates[int(ind)]
    c = 0
    ind = int(seed[0]) * 2 + 1
    for i in range(25):
        for j in range(25):
            climate.append(tuple(color))
            c += 1
            last = 0 - (int(seed[c])-int(seed[c-1]))/4
            if i > 0:
                last = (int(seed[c])-int(seed[c-(i * 25)]))/4
            ind += (int(seed[c])-int(seed[c-1]))/4 + last
            if ind < 0:
                ind = 0
            elif ind > 19:
                ind = 19
            color = climate_templates[19 - int(ind)]
            all_regions_seeds.append(int(str(c)+str(int(seed[:200])//c*(14+c))))
            all_regions.append((altitude[len(all_regions_seeds)-1]))
    print(all_regions)


def draw_world_climate_altitude():
    c = 0
    for i in range(25):
        for j in range(25):
            color = climate[c]
            c += 1
            pygame.draw.rect(screen, color, ((i + 1) * size, (j + 2) * size, size, size))
    c = 0
    for i in range(25):
        for j in range(25):
            color = altitude[c]
            c += 1
            pygame.draw.rect(screen, color, ((i + 27) * size, (j + 2) * size, size, size))

    for v in range(20):
        pygame.draw.rect(screen, climate_templates[v], ((v + 1) * size, 0, size, size))
        pygame.draw.rect(screen, climate_templates[19 - v], ((v + 1) * size, size, size, size))

def draw_world():
    c = 0
    for i in range(25):
        for j in range(25):
            color = altitude[c]
            c += 1
            pygame.draw.rect(screen, color, ((i + 27) * size, (j + 2) * size, size, size))

    for v in range(25):
        pygame.draw.rect(screen, altitude_templates[v], ((v + 1) * size, 0, size, size))
    for v in range(len(altitude_detailed_templates)):
        pygame.draw.rect(screen, altitude_detailed_templates[v], ((v + 1) * size//8, size, size, size))


user_seed = random.randint(0, 100000000)
create_world(user_seed)
print(user_seed)


while True:
    pygame.display.flip()
    screen.fill((10, 10, 10))
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        pass


    # draw_world_climate_altitude()
    draw_world()


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    timer += 1
    clock.tick(fps)