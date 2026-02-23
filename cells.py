import random
import pygame

pygame.init()
info = pygame.display.Info()
screen_width = info.current_w
screen_height = info.current_h-60
screen = pygame.display.set_mode((screen_width, screen_height))
clock = pygame.time.Clock()
fps = 60
font1 = pygame.font.Font(None, 72)
size = 100

timer = 0
speed = 10

all_cells_xy = []
all_cells = []
energy = []
energy_power = []
organic = []
organic_power = []


def draw_cell(x, y, color):
    pygame.draw.circle(screen, color, (x, y), 20)

def draw_all_cells():
    random_now = random.randint(0, 255)
    # for cell in all_cells_xy:
    #     index_cell = all_cells_xy.index(cell)

    for cell in all_cells_xy:
        index_cell = all_cells_xy.index(cell)
        cell_genom = all_cells[index_cell]
        if cell_genom[1] >= 128 and cell_genom[2] >= 128 and cell_genom[3] >= 128:
            color = (200, 200, 200)
        elif max(cell_genom[1], cell_genom[2], cell_genom[3]) == cell_genom[1]:
            color = (200, 100, 100)
        elif max(cell_genom[1], cell_genom[2], cell_genom[3]) == cell_genom[2]:
            color = (100, 200, 100)
        else:
            color = (100, 100, 200)
        if timer % speed == 0:
            pygame.draw.rect(screen, color, (cell[0], cell[1], size, size))
            # pygame.draw.rect(screen, (cell_genom[1], cell_genom[2], cell_genom[3]), (cell[0], cell[1], size, size))


        if color == (100, 200, 100):
            cell[3] += 1
            if (cell[0], cell[1]) in energy:
                energy_power[energy.index((cell[0], cell[1]))] += 1
            else:
                energy.append((cell[0], cell[1]))
                energy_power.append(250)
        elif color == (200, 100, 100) and (cell[0], cell[1]) in organic and organic_power[organic.index((cell[0], cell[1]))] > 0:
            organic_power[organic.index((cell[0], cell[1]))] -= 1
            cell[3] += 1
        else:
            cell[3] -= 1
        if cell[3] <= 0 or ((cell[0], cell[1]) in energy and energy_power[energy.index((cell[0], cell[1]))] >= 1000 and not color == (100, 100, 200)):
            if (cell[0], cell[1]) in organic:
                organic_power[organic.index((cell[0], cell[1]))] += 250
            else:
                organic.append((cell[0], cell[1]))
                organic_power.append(250)
            del all_cells[index_cell]
            del all_cells_xy[index_cell]

        if cell_genom[4] in range(random_now-5, random_now+5):
            create_scion_side = (0, 0)
            if cell_genom[5] > cell_genom[6] and cell_genom[5] > cell_genom[7] and cell_genom[5] > cell_genom[8]:
                create_scion_side = (1, 0)
            elif cell_genom[6] > cell_genom[5] and cell_genom[6] > cell_genom[7] and cell_genom[6] > cell_genom[8]:
                create_scion_side = (0, 1)
            elif cell_genom[7] > cell_genom[6] and cell_genom[7] > cell_genom[5] and cell_genom[7] > cell_genom[8]:
                create_scion_side = (-1, 0)
            elif cell_genom[8] > cell_genom[6] and cell_genom[8] > cell_genom[7] and cell_genom[8] > cell_genom[5]:
                create_scion_side = (0, -1)
            x, y = cell[0]+size*create_scion_side[0], cell[1]+size*create_scion_side[1]
            all_xy = []
            for xy in all_cells_xy:
                all_xy.append((xy[0], xy[1]))
            if (x, y) not in all_xy:
                create_scion(x, y, cell_genom)
        random_mut = random.randint(5, len(cell_genom)-1)
        cell_genom[random_mut] += random.randint(-1 * cell_genom[0] // 10, 1 * cell_genom[1] // 10)
        cell_genom[0] += random.randint(-1 * cell_genom[0] // 10, 1 * cell_genom[1] // 10)
        if cell_genom[random_mut] > 255:
            cell_genom[random_mut] = 255
        elif cell_genom[random_mut] < 0:
            cell_genom[random_mut] = 0

    if timer % speed == 0:
        for en_xy in organic:
            power = organic_power[organic.index(tuple(en_xy))] // 160
            en_xy = [en_xy[0]+size//2, en_xy[1]+size//2]
            if power > 1.7:
                power = 1.7
            pygame.draw.circle(screen, (150 * power, 50 * power, 150 * power), en_xy, size/4)
        for en_xy in energy:
            power = energy_power[energy.index(tuple(en_xy))] // 160
            en_xy = [en_xy[0]+size//2, en_xy[1]+size//2]
            if power > 1.7:
                power = 1.7
            pygame.draw.circle(screen, (50 * power, 50 * power, 150 * power), en_xy, size/8)

        text = font1.render(str(len(all_cells)), False, (255, 255, 255))
        screen.blit(text, (20, 20))

def add_cell():
    pos_mouse = list(pygame.mouse.get_pos())
    pos_mouse[0] = pos_mouse[0]//size*size
    pos_mouse[1] = pos_mouse[1]//size*size
    data_to_add = [pos_mouse[0], pos_mouse[1], len(all_cells_xy), 500]
    all_cells_xy.append(data_to_add)
    cell_genom = []
    for i in range(20):
        cell_genom.append(random.randint(0, 255))
    all_cells.append(cell_genom)

def create_scion(x, y, genom_parent):
    all_cells_xy.append([x, y, len(all_cells_xy), 500])
    genom_parent[4] = random.randint(0, 255)

    r = random.randint(5, len(genom_parent)-1)
    genom_parent[r] += random.randint(-1 * genom_parent[0] // 10, 1 * genom_parent[1] // 10)
    if genom_parent[r] > 255:
        genom_parent[r] = 255
    elif genom_parent[r] < 0:
        genom_parent[r] = 0
    all_cells.append(genom_parent)

    # for i in range(5, len(genom_parent)):
    #     genom_parent[i] += random.randint(-1 * genom_parent[0]//10, 1 * genom_parent[1]//10)
    #     if genom_parent[i] > 255:
    #         genom_parent[i] = 255
    #     elif genom_parent[i] < 0:
    #         genom_parent[i] = 0
    # all_cells.append(genom_parent)

add_cell()

while True:
    if timer % speed == 0:
        pygame.display.flip()
        screen.fill((10, 10, 10))
        dt = clock.tick(fps) / 1000
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            add_cell()
        if keys[pygame.K_q]:
            size -= 4
        if keys[pygame.K_e]:
            size += 4

    timer += 1

    draw_all_cells()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    if timer % speed == 0:
        clock.tick(fps)