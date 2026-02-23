import math
import random
from operator import index

import pygame

pygame.init()
info = pygame.display.Info()
screen_width = info.current_w
screen_height = info.current_h-60
screen = pygame.display.set_mode((screen_width, screen_height))
clock = pygame.time.Clock()
fps = 60
font1 = pygame.font.Font(None, 72)
size = 120
place_to = False

colors = {'b': (50, 50, 150),
          'c': (40, 100, 100),
          'g': (40, 100, 40),
          'p': (100, 40, 100),
          'y': (100, 100, 40),
          'r': (100, 40, 40), }
all_templates = [((0, 0), (0, -1), (0, 1), (1, 0), (1, -1), (1, 1)),
                 ((-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)),
                 ((-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)),
                 ((-1, 0), (0, 0), (1, 0), (-1, -1)),
                 ((-1, 0), (0, 0), (1, 0), (1, -1)),
                 ((-1, 0), (0, 0), (1, 0), (-1, 1)),
                 ((-1, 0), (0, 0), (1, 0), (1, 1)),
                 ((-1, -1), (0, 0), (1, 1)),
                 ((1, -1), (0, 0), (-1, 1)),
                 ((1, -1), (0, 0)),
                 ((-1, -1), (0, 0)),
                 ((-2, 0), (-1, 0), (0, 0), (1, 0)),
                 ((0, -2), (0, -1), (0, 0), (0, 1)),
                 ((-1, 0), (0, 0), (1, 0)),
                 ((0, -1), (0, 0), (0, 1)),
                 ((-1, 0), (0, 0), (1, 0), (1, 0)),
                 ((-1, 0), (0, 0), (1, 0), (-1, 0)),
                 ((0, -1), (0, 0), (0, 1), (1, 0)),
                 ((0, -1), (0, 0), (0, 1), (-1, 0))]

xy_window = []
xy_empty_window = []
window_to_place = []
window = [['-' for _ in range(8)] for _ in range(8)]
color_now = '-'
template_now = False

for i in range(8):
    for j in range(8):
        xy_window.append((size * (i + 0.5), size * (j + 0.5)))
        xy_empty_window.append((size * (i + 0.5), size * (j + 0.5)))

window[0][0] = 'b'
window[1][0] = 'y'
window[0][1] = 'c'
print(*window, sep='\n')
print(*xy_window, sep='\n')

# for i1 in range(8):
#     for j1 in range(8):
#         window[i1][j1] = random.choice(['b', 'c', 'g', 'p', 'y', 'r',])


def check_empty():
    global xy_empty_window
    c = 0
    xy_empty_window.clear()
    for i in range(8):
        for j in range(8):
            index_i = c // 8
            index_j = c % 8
            if window[index_i][index_j] == '-':
                xy_empty_window.append((xy_window[c]))
            c += 1

check_empty()

def draw_bg_window():
    for i in range(8):
        for j in range(8):
            if window[i][j] == '-':
                color = (40, 40, 60)
            else:
                continue
            color_back = [0, 0, 0]
            color_front = [0, 0, 0]
            for l in range(3):
                color_back[l] = color[l] * 0.75
                color_front[l] = color[l] * 1.25
            pygame.draw.rect(screen, (0, 0, 0), (size * (i + 0.2), size * (j + 0.2), size*1.05, size*1.05))
            pygame.draw.rect(screen, color_back, (size * (i + 0.25), size * (j + 0.25), size*0.95, size*0.95))
            pygame.draw.rect(screen, color_front, (size * (i + 0.25), size * (j + 0.25), size*0.8, size*0.8))
            pygame.draw.rect(screen, color, (size * (i + 0.4), size * (j + 0.4), size*0.65, size*0.65))

def draw_window():
    for i in range(8):
        for j in range(8):
            if window[i][j] == '-' or window[i][j] == '*':
                continue
            else:
                color = colors[window[i][j]]
            color_back = [0, 0, 0]
            color_front = [0, 0, 0]
            for l in range(3):
                color_back[l] = color[l] * 0.75
                color_front[l] = color[l] * 1.25
            pygame.draw.rect(screen, (0, 0, 0), (size * (i + 0.2), size * (j + 0.2), size*1.05, size*1.05))
            pygame.draw.rect(screen, color_back, (size * (i + 0.25), size * (j + 0.25), size*0.95, size*0.95))
            pygame.draw.rect(screen, color_front, (size * (i + 0.25), size * (j + 0.25), size*0.8, size*0.8))
            pygame.draw.rect(screen, color, (size * (i + 0.4), size * (j + 0.4), size*0.65, size*0.65))

    for i1 in range(8):
        c = 0
        if '-' not in window[i1]:
            window[i1] = ['-' for _ in range(8)]
            check_empty()
        for j1 in range(8):
            if window[j1][i1] != '-':
                c += 1
        if c == 8:
            for j2 in range(8):
                window[j2][i1] = '-'
            check_empty()

def draw_mouse(x_s, y_s, color, templ):
    color = colors[color]
    color_back = [0, 0, 0]
    color_front = [0, 0, 0]
    for l in range(3):
        color_back[l] = color[l] * 0.75
        color_front[l] = color[l] * 1.25
    for xy_templ in all_templates[templ]:
        x = x_s + size * xy_templ[0]
        y = y_s + size * xy_templ[1]
        pygame.draw.rect(screen, (0, 0, 0), (x-size*0.05, y-size*0.05, size*1.05, size*1.05))
        pygame.draw.rect(screen, color_back, (x, y, size * 0.95, size * 0.95))
        pygame.draw.rect(screen, color_front, (x, y, size * 0.8, size * 0.8))
        pygame.draw.rect(screen, color, (x + size*0.15, y+size*0.15, size * 0.65, size * 0.65))

def draw_window_to_place():
    if len(window_to_place) < 1 or window_to_place == [(-1, '-'), (-1, '-'), (-1, '-')]:
        window_to_place.clear()
        for l in range(3):
            window_to_place.append((random.randint(0, len(all_templates)-1), random.choice(list(colors.keys()))))
    xy = ((size*10, size*1.5), (size*10, size*6), (size*13.75, size*3.75))
    for block_tp in window_to_place:
        if block_tp != (-1, '-'):
            x_s = xy[window_to_place.index(block_tp)][0]
            y_s = xy[window_to_place.index(block_tp)][1]
            for xy_templ in all_templates[block_tp[0]]:
                x = x_s + size * xy_templ[0]
                y = y_s + size * xy_templ[1]
                color = colors[block_tp[1]]
                color_back = [0, 0, 0]
                color_front = [0, 0, 0]
                for l in range(3):
                    color_back[l] = color[l] * 0.75
                    color_front[l] = color[l] * 1.25
                pygame.draw.rect(screen, (0, 0, 0), (x-size*0.05, y-size*0.05, size*1.05, size*1.05))
                pygame.draw.rect(screen, color_back, (x, y, size * 0.95, size * 0.95))
                pygame.draw.rect(screen, color_front, (x, y, size * 0.8, size * 0.8))
                pygame.draw.rect(screen, color, (x + size*0.15, y+size*0.15, size * 0.65, size * 0.65))

def check_near_empty(x_s, y_s, color, type_block):
    all_near_xy = []
    for part in all_templates[type_block]:
        x = x_s + size * part[0]
        y = y_s + size * part[1]
        min_dist = 100
        near_xy = (0, 0)
        for xy in xy_window:
            dist = math.sqrt((xy[0] - x) ** 2 + (xy[1] - y) ** 2)
            if min_dist > dist:
                min_dist = dist
                near_xy = (xy[0], xy[1])
        if min_dist < 100:
            all_near_xy.append(near_xy)
        else:
            return
    # if len(all_near_xy) == len(all_templates[type_block]):
    # print(all_near_xy)
    # print(len(all_near_xy), len(all_templates[type_block]))
    all_near_xy_set = list(set(all_near_xy))
    all_near_xy_set.sort()
    all_near_xy.sort()
    place = True
    for empty_xy in all_near_xy:
        if empty_xy not in xy_empty_window:
            place = False
    if all_near_xy_set == all_near_xy and place:
        for i in range(len(all_templates[type_block])):
            draw_near(all_near_xy[i], color)
        return all_near_xy
    else:
        return False

def draw_near(xy, c):
    x = xy[0]- size * 0.25
    y = xy[1] - size * 0.25
    color = [0, 0, 0]
    for i in range(3):
        color[i] = colors[c][i] * 1.2
    color[2] *= 1.1
    color_back = [0, 0, 0]
    color_front = [0, 0, 0]
    for l in range(3):
        color_back[l] = color[l] * 0.75
        color_front[l] = color[l] * 1.25
    pygame.draw.rect(screen, (0, 0, 0), (x-size*0.05, y-size*0.05, size*1.05, size*1.05))
    pygame.draw.rect(screen, color_back, (x, y, size * 0.95, size * 0.95))
    pygame.draw.rect(screen, color_front, (x, y, size * 0.8, size * 0.8))
    pygame.draw.rect(screen, color, (x + size*0.15, y+size*0.15, size * 0.65, size * 0.65))

def add_block(template, c):
    for i in range(len(template)):
        print(template)
        index_i = xy_window.index(template[i])//8
        index_j = xy_window.index(template[i])%8
        window[index_i][index_j] = c
    check_empty()

while True:
    pygame.display.flip()
    screen.fill((20, 30, 30))
    dt = clock.tick(fps) / 1000
    pos_mouse = pygame.mouse.get_pos()
    keys = pygame.key.get_pressed()
    if keys[pygame.K_1] and not window_to_place[0] == (-1, '-'):
        template_now = window_to_place[0][0]
        color_now = window_to_place[0][1]
    elif keys[pygame.K_2] and not window_to_place[1] == (-1, '-'):
        template_now = window_to_place[1][0]
        color_now = window_to_place[1][1]
    elif keys[pygame.K_3] and not window_to_place[2] == (-1, '-'):
        template_now = window_to_place[2][0]
        color_now = window_to_place[2][1]
    else:
        draw_window_to_place()

    draw_bg_window()

    if template_now and template_now != '-':
        place_to = check_near_empty(pos_mouse[0], pos_mouse[1], color_now, template_now)

    draw_window()
    draw_window_to_place()
    if template_now and template_now != '-':
        draw_mouse(pos_mouse[0]-size/2, pos_mouse[1]-size/2, color_now, template_now)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONUP and place_to and template_now:
            window_to_place[window_to_place.index((template_now, color_now))] = (-1, '-')
            add_block(place_to, color_now)
            color_now = '-'
            template_now = False

    clock.tick(fps)