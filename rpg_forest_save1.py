import random

run = True
dev = False
nick = ''
pswd = 0
players = []
k = 1
numh = 1
locations_open = 1
locations = ['Глибокий ліс', 'Палатка туристів', 'Ставок', 'Галявина']
location_now = 1
location_forest = ['Вовкулака', 20, 150, 'Дух лісу', 40, 50, 'Розлючений ведмідь', 11, 300]
location_tourists = ['Темний воїн', 15, 200, 'Темний маг', 15, 175, 'Темний вовкулака', 30, 100]
location_pool = ['Крокодил', 15, 200, 'Змія', 75, 25, 'Лох-Неське чудовисько', 5, 350]
heroes = ['Малакар', 'некромант', 20, 190, 'Дрейк', 'інженер', 17, 230, 'Рагнар', 'танк', 13, 350, 'Люміна', 'маг', 15, 200, 'Аріель', 'лучник', 30, 125]
level = 1
count_level = 0
coin = 75
entity = 'Вовкулака'
things1 = ['Зілля зцілення', 'Щит']
things2 = ['Ядовитий клинок', 'Яд', 'Молот']
things3 = ['Щит з колючками', 'Ріг']
stones = ['Червоний камінь', 'Жовтий камінь', 'Фіолетовий камінь', 'Синій камінь', 'Зелений камінь', 'Сірий камінь', 'Помаранчевий камінь']
funct = ['', '', '', '', '', '', '']
items = []
hero = heroes[0]
max_health = int(heroes[3])
health = max_health
atack_hero = int(heroes[2])
atack_entity = 25
critical_atack = 10
health_entity = 100
freeze_hero = False
freeze_entity = False
shield = 0
poison = 0
fire_entity = 0
baf = 0


def space():
    print("╠═")
    input('╠Натисніть "Enter" щоб перейти далі')
    print("╠═")

def check_level():
    global level
    global locations_open
    if level >= 6:
        locations_open = 4
    elif level >= 4:
        locations_open = 3
    elif level >= 2:
        locations_open = 2


def check_new_level():
    global count_level
    global level
    global coin
    global max_health
    global health
    if count_level >= 3:
        level += 1
        count_level = 0
        print('║Новий рівень героя -', level)
        print('╠═')
        print('║Нагороди', level, 'рівня:')
        if (level % 2 != 0):
            for i in range(int((level - 1) / 3 + 0.5)):
                add_random_item()
        if (level % 2 == 0):
            print("║+", ((level - 1) * 2) + 10, " до максимального здоров'я", sep='')
            max_health += ((level - 1) * 2) + 10
        print("║х", int((level - 1) * 5 + 5), " монет", sep='')
        coin += int((level - 1) * 5 + 5)
        print("║Відновлення", int((max_health - health) / 1.25), "здоров'я")
        health += int((max_health - health) / 1.25)
        space()


def add_random_item():
    global dev
    chance = random.randint(0, 100)
    if dev:
        print(chance)
    if chance >= 95:
        tem = random.randint(0, len(stones) - 1)
        items.append(stones[tem])
        print('║', stones[tem], ' додано до інвентарю!', sep='')
    elif chance >= 85:
        tem = random.randint(0, len(things3) - 1)
        items.append(things3[tem])
        print('║', things3[tem], ' додано до інвентарю!', sep='')
    elif chance >= 60:
        tem = random.randint(0, len(things2) - 1)
        items.append(things2[tem])
        print('║', things2[tem], ' додано до інвентарю!', sep='')
    else:
        tem = random.randint(0, len(things1) - 1)
        items.append(things1[tem])
        print('║', things1[tem], ' додано до інвентарю!', sep='')


def check_inventory():
    print('╠═')
    print('║Інвентар')
    print('╠═')
    for j in range(len(items)):
        print('║', items[j], sep='')
    print('╠═')
    print('║ ')
    space()


def use_stone(stone):
    global health
    global max_health
    global health_entity
    global freeze_entity
    global baf
    global atack_hero
    global fire_entity
    global critical_atack
    if random.randint(0, 3) == 3:
        health_entity -= 30
        health -= 30
        print('║Камінь вибухнув! Ви та ворог отримуєте 30 одиниць шкоди.')
    else:
        if 'Червоний' in stone:
            print('║Камінь сфокусував енергію сонця на противнику та завдав йому 40 шкоди!')
        elif 'Сірий' in stone:
            freeze_entity = True
            print('║Ви кинули камінь в противника та оглушили його!')
        elif 'Зелений' in stone:
            health += int((max_health - health) * 0.75)
            print(f"║Камінь ввібрав силу землі та відновив вам {int((max_health - health) * 0.75)} здоров'я")
        elif 'Фіолетовий' in stone:
            baf += atack_hero
            print(f'║Камінь ввібрав енергію ночі та надав вам баф до атаки в {atack_hero}!')
        elif 'Помаранчевий' in stone:
            critical_atack = 95
            print('║Камінь сфокусував свою енергію на вашій зброї - тепер критичний шанс дорівнює 95%!')
        elif 'Жовтий' in stone:
            fire_entity += 60
            print('║Камінь сфокусував енергію сонця на противнику та підпалив його!')
        elif 'Синій' in stone:
            freeze_entity = True
            health_entity -= 10
            print('║Камінь сфокусував енергію снігу на противнику, заморозивши та завдавши йому 10 шкоди!')


def open_inventory():
    global health
    global shield
    global poison
    global baf
    global atack_hero
    global entity
    global health_entity
    global freeze_entity
    v = 0
    for v in range(len(items)):
        print('║', v + 1, '. ', items[v], sep='')
    print('║', v + 2, '. Назад.', sep='')
    print('╠═')
    temp = int(input("╠ "))
    print('╠═')
    if temp < len(items) + 1:
        if items[temp - 1] == 'Щит':
            shield += 80
            print('║Щит активовано!')
        elif items[temp - 1] == 'Зілля зцілення':
            health += 30
            print("║Ви зцілили 30 здоров'я.")
        elif items[temp - 1] == 'Ядовитий клинок':
            baf += int(atack_hero / 2)
            poison += 40
            print('║Наступний удар ви завдасте ядовитим клинком!')
        elif items[temp - 1] == 'Щит з колючками':
            shield += 50
            print('║Щит з колючками активовано!')
        elif items[temp - 1] == 'Яд':
            poison += 60
            print('║Ви кинули у ворога флакон з ядом!')
        elif items[temp - 1] == 'Молот':
            baf += atack_hero
            freeze_entity = True
            print('║Наступний удар ви нанесете молотом!')
        elif items[temp - 1] == 'Ріг':
            print('║Ви протрубили у ріг!')
            chan = random.randint(0, 100)
            if dev:
                print(chan)
            if chan > 90:
                print('║Із-під землі вийшли отруйні гази, що отравили ворога!')
                poison += 70
            elif chan > 60:
                print(f'║Лучники, що почули ваш ріг прийшли вам на допомогу та завдали {entity} 45 пошкоджень!')
                health_entity -= 45
            else:
                print('║Могутні корені дерев, почувши ваш ріг, заважають ворогу зробити удар!')
                freeze_entity = True
        elif 'камінь' in items[temp - 1]:
            use_stone(items[temp - 1])
        del items[temp - 1]


def entity_atack():
    global health
    global atack_entity
    global entity
    global freeze_entity
    global hero
    global shield
    if shield > 100:
        shield = 100
    if dev:
        print(shield)
    if not freeze_entity:
        if random.randint(0, 100) > 10:
            print('║', entity, ' атакував вас на ', atack_entity - int(atack_entity * (shield / 100)), '!', sep='')
            health -= atack_entity - int(atack_entity * (shield / 100))
        elif random.randint(0, 10) > 5:
            print('║', entity, ' промахнувся!', sep='')
        else:
            print('║', entity, ' наніс критичний удар в ', (atack_entity * 3) - int(atack_entity * (shield / 100)), '!',
                  sep='')
            health -= (atack_entity * 3) - int(atack_entity * (shield / 100))
    else:
        print('║Ворог не може завдати удар!')
        freeze_entity = False
    print("║Здоров'я", hero, '-', health)
    shield = 0
    space()

def atack():
    global health_entity
    global atack_hero
    global entity
    global poison
    global baf
    global critical_atack
    global fire_entity
    if random.randint(0, 100) > critical_atack:
        print('║Ви атакували ', entity, ' на ', atack_hero + baf, '!', sep='')
        health_entity -= atack_hero + baf
    elif random.randint(0, critical_atack) > critical_atack - 5:
        print('║Ви  промахнулись!')
    else:
        print('║Ви нанесли критичний удар ', entity, ' в ', atack_hero * 3 + baf, '!', sep='')
        health_entity -= atack_hero * 3 + baf
    if poison > 0:
        if poison >= atack_hero / 2:
            print('║Яд наніс ', entity, ' ', int(atack_hero / 2), ' пошкоджень!', sep='')
            poison -= int(atack_hero / 2)
            health_entity -= int(atack_hero / 2)
        else:
            print('║Яд наніс ', entity, ' ', poison, ' пошкоджень!', sep='')
            health_entity -= poison
            poison = 0
    if fire_entity > 0:
        if fire_entity >= atack_hero / 2:
            print('║Вогонь наніс ', entity, ' ', int(atack_hero / 2), ' пошкоджень!', sep='')
            fire_entity -= int(atack_hero / 2)
            health_entity -= int(atack_hero / 2)
        else:
            print('║Вогонь наніс ', entity, ' ', fire_entity, ' пошкоджень!', sep='')
            health_entity -= fire_entity
            fire_entity = 0
    print("║Здоров'я", entity, '-', health_entity)
    baf = 0


def print_entity():
    global location_now
    global entity
    global atack_entity
    global health_entity
    print('║')
    print("╠═")
    num = random.randint(1, 3)
    if location_now == 1:
        entity = location_forest[3 * (num - 1)]
        print('║Ваш ворог - ', entity, '. Атака - ', location_forest[3 * (num - 1) + 1], ". Здоров'я - ",
              location_forest[3 * (num - 1) + 2], '.', sep='')
        atack_entity = location_forest[3 * (num - 1) + 1]
        health_entity = location_forest[3 * (num - 1) + 2]
    elif location_now == 2:
        entity = location_tourists[3 * (num - 1)]
        print('║Ваш ворог - ', entity, '. Атака - ', location_tourists[3 * (num - 1) + 1], ". Здоров'я - ",
              location_tourists[3 * (num - 1) + 2], '.', sep='')
        atack_entity = location_tourists[3 * (num - 1) + 1]
        health_entity = location_tourists[3 * (num - 1) + 2]
    elif location_now == 3:
        entity = location_pool[3 * (num - 1)]
        print('║Ваш ворог - ', entity, '. Атака - ', location_pool[3 * (num - 1) + 1], ". Здоров'я - ",
              location_pool[3 * (num - 1) + 2], '.', sep='')
        atack_entity = location_pool[3 * (num - 1) + 1]
        health_entity = location_pool[3 * (num - 1) + 2]
    elif location_now == 4:
        entity = location_forest[3 * (num - 1)]
        print('║Ваш ворог - ', entity, '. Атака - ', location_forest[3 * (num - 1) + 1], ". Здоров'я - ",
              location_forest[3 * (num - 1) + 2], '.', sep='')


def lotery():
    global coin
    print('║')
    print("╠═")
    print("║Казино")
    print("╠═")
    print("║Введіть ставку:")
    lot = int(input('╠'))
    if lot > 19 and lot <= coin:
        coin -= lot
        ch = random.randint(0, 100)
        if ch > 99:
            print(f"║Найвища винагорода! Винагорода: {lot * 10} монет")
            coin += lot * 10
        elif ch > 89:
            print(f"║Висока винагорода! Винагорода: {lot * 2} монет")
            coin += lot * 2
        elif ch > 60:
            print("║Виходите в нуль!")
            coin += lot
        else:
            print("║Ви програли!")
    elif lot < 20:
        print('║Занизька ставка!')
    else:
        print('║Недостатньо монет!')
    print("╠═")
    space()

def shop():
    global items
    global things1
    global things2
    global things3
    global coin
    print('║')
    print("╠═")
    print("║Магазин")
    print("╠═")
    item1 = things1[random.randint(0, len(things1) - 1)]
    print("║1. 10 монет -", item1)
    item2 = things1[random.randint(0, len(things1) - 1)]
    print("║2. 10 монет -", item2)
    item3 = things2[random.randint(0, len(things2) - 1)]
    print("║3. 20 монет -", item3)
    item4 = things2[random.randint(0, len(things2) - 1)]
    print("║4. 20 монет -", item4)
    print("║5. 20 монет - випадковий предмет")
    item5 = things3[random.randint(0, len(things3) - 1)]
    print("║6. 50 монет -", item5)
    item6 = things3[random.randint(0, len(things3) - 1)]
    print("║7. 50 монет -", item6)
    item7 = stones[random.randint(0, len(stones) - 1)]
    print("║8. 75 монет -", item7)
    print("║9. Вийти в меню")
    print("╠═")
    item = int(input('╠'))
    print("╠═")
    if item == 1 and coin >= 10:
        print("║Ви придбали", item1)
        items.append(item1)
        coin -= 10
    elif item == 2 and coin >= 10:
        print("║Ви придбали", item2)
        items.append(item2)
        coin -= 10
    elif item == 3 and coin >= 20:
        print("║Ви придбали", item3)
        items.append(item3)
        coin -= 20
    elif item == 4 and coin >= 20:
        print("║Ви придбали", item4)
        items.append(item4)
        coin -= 20
    elif item == 5 and coin >= 20:
        print("║Ви придбали випадковий предмет")
        add_random_item()
        coin -= 20
    elif item == 6 and coin >= 50:
        print("║Ви придбали", item5)
        items.append(item5)
        coin -= 50
    elif item == 7 and coin >= 50:
        print("║Ви придбали", item6)
        items.append(item6)
        coin -= 50
    elif item == 8 and coin >= 75:
        print("║Ви придбали", item7)
        items.append(item7)
        coin -= 75
    else:
        print("║Недостатньо монет або неправильний ввід")
    space()


def print_battle():
    global freeze_hero
    global atack_entity
    global health_entity
    print('╠═')
    print('║1. Атакувати.')
    print('║2. Використати інвентар.')
    print('╠═')
    tem1 = int(input('╠'))
    if tem1 == 1 and not freeze_hero:
        atack()
        if health_entity > 0:
            entity_atack()
    elif tem1 == 1 and freeze_hero:
        print('║Ви не можете атакувати!')
        freeze_hero = False
        if health_entity > 0:
            entity_atack()
            print_battle()
    else:
        open_inventory()
    print('║')

def auto_save():
    global level
    global count_level
    global coin
    global locations_open
    global hero
    global health
    global max_health
    global atack_hero
    global items
    global things1
    global things2
    global things3
    global stones
    global nick
    global pswd
    items_save = '00'
    for e in range(len(items)):
        if items[e] in things1:
            items_save = items_save + '1' + str(things1.index(items[e]))
        elif items[e] in things2:
            items_save = items_save + '2' + str(things2.index(items[e]))
        elif items[e] in things3:
            items_save = items_save + '3' + str(things3.index(items[e]))
        elif items[e] in stones:
            items_save = items_save + '4' + str(stones.index(items[e]))

    so = open('save_data.txt', 'w', encoding='utf-8')
    print(nick, pswd, level, count_level, hero, coin, health, max_health, locations_open, atack_hero, items_save, file = so)
    so.close()

def location():
    global location_now
    global locations_open
    global locations
    global count_level
    global numh
    global health
    global max_health
    global health_entity
    global coin
    global critical_atack
    global poison
    global fire_entity
    global nick
    global pswd
    check_level()
    print('║')
    print("╠═")
    print("║  Локакції")
    print("╠═")
    print("║ 1. Глибокий ліс.")
    if locations_open > 1:
        print("║ 2. Палатка туристів.")
    if locations_open > 2:
        print("║ 3. Ставок.")
    if locations_open > 3:
        print("║ 4. Галявина.")
    print('║ ', locations_open + 1, '. Назад.', sep='')
    print("╠═")
    location_now = int(input("╠"))
    if location_now < locations_open + 1:
        print('║Вибрана локація -', locations[location_now - 1])
        print('║')
        print('║Гра починається!')
        print_entity()
        while health > 0 and health_entity > 0:
            print_battle()
        print('║')
        if health > 0:
            print('║Ви перемогли та отримали 20 монет!')
            count_level += 1
            health += int((max_health - health) / 3)
            print('║')
            print('║Додаткові монети:', poison + fire_entity + (0 - (health_entity)))
            coin += 20 + poison + fire_entity + (0 - (health_entity))
            poison = 0
            fire_entity = 0
        else:
            print('║Ви програли!')
            health = max_health
        print('║')
        critical_atack = 10
        check_new_level()
        if pswd!=0:
            auto_save()
    space()

def find():
    global health
    print('║')
    print("╠═")
    if health > 20:
        print("║Ви вирішили пошукати щось поблизу.")
        if random.randint(0, 100) < 25:
            print("║Вам пощастило! ")
            add_random_item()
        else:
            health -= 10
            print("║Вам непощастило.")
            print("║Ви поранились на 10 здоров'я.")
            print("║Здоров'я", hero, "-", health)
    else:
        print("║Ви не можете шукати щось поблизу із таким рівнем здоров'я")
    space()


def hero_level():
    global level
    global health
    global max_health
    global count_level
    print('║')
    print('╠═')
    print('║Рівень героя -', level)
    print('╠═')
    print('║Рівень ', level + 1, ' (', count_level, '/3)', sep='')
    print('╠═')
    print('║Нагороди', level + 1, 'рівня:')
    if ((level + 1) % 2 != 0):
        print("║х", int(level / 3 + 0.5), " випадковий предмет", sep='')
    if ((level + 1) % 2 == 0):
        print("║+", (level * 2) + 10, " до максимального здоров'я", sep='')
    print("║х", int(level * 5 + 5), " монет", sep='')
    print("║Відновлення", int((max_health - health) / 2), "здоров'я")
    space()

def load_game():
    global players
    global level
    global count_level
    global coin
    global locations_open
    global hero
    global health
    global max_health
    global atack_hero
    global items
    global things1
    global things2
    global things3
    global stones
    players.clear()
    file = open('save_data.txt', 'r', encoding='utf-8')
    players = file.read().split()
    file.close()

    nick = input('║Введіть логін: ')
    while not players[0]==nick:
        nick = input('║Такого логіну не існує. Спробуйте ще раз: ')
    password = input('║Введіть пароль:')
    while (int(players[1])-1) / 14881488 != int(password):
        password = input('║Неправильний пароль. Спробуйте ще раз: ')
    level = players[2]
    count_level = players[3]
    hero = players[4]
    coin = players[5]
    health = players[6]
    max_health = players[7]
    locations_open = players[8]
    atack_hero = players[9]
    items_load = players[10]
    items.clear()
    for e in range(0, len(items_load), 2):
        if items_load[e]=='1':
            items.append(things1[int(items_load[e+1])])
        elif items_load[e]=='2':
            items.append(things2[int(items_load[e+1])])
        elif items_load[e]=='3':
            items.append(things3[int(items_load[e+1])])
        elif items_load[e]=='4':
            items.append(stones[int(items_load[e+1])])
        else:
            print('║Виникла помилка під час запису предметів!')

    print('║Гру завантажено!')
    space()

def save_game():
    global players
    global level
    global count_level
    global coin
    global locations_open
    global hero
    global health
    global max_health
    global atack_hero
    global items
    global things1
    global things2
    global things3
    global stones
    global nick
    global pswd
    nick = input('║Придумайте логін для зберігання: ')
    password = input('║Придумайте пароль:')
    while len(password) < 6 or not password.isdigit():
        if len(password)<6:
            password = input('║Пароль має містити щонайменше 6 символів. Придумайте інший: ')
        else:
            password = input('║Пароль має містити лише цифри. Придумайте інший: ')
    pswd = int(password) * 14881488 + 1

    do_save = input('║Увага! При новому зберіганні всі минулі зберігання видаляються! Ви дійсно цього бажаєте? (1-так, інше-ні): ')
    if do_save=='1':

        items_save = '00'
        for e in range(len(items)):
            if items[e] in things1:
                items_save = items_save+'1'+str(things1.index(items[e]))
            elif items[e] in things2:
                items_save = items_save+'2'+str(things2.index(items[e]))
            elif items[e] in things3:
                items_save = items_save+'3'+str(things3.index(items[e]))
            elif items[e] in stones:
                items_save = items_save+'4'+str(stones.index(items[e]))
            else:
                print('║Виникла помилка під час запису предметів.')

        so = open('save_data.txt', 'w+', encoding='utf-8')
        print(nick, pswd, level, count_level, hero, coin, health, max_health, locations_open, atack_hero, items_save, file=so)
        so.close()
        players.clear()
        file = open('save_data.txt', 'r', encoding='utf-8')
        players = file.read().split()
        file.close()

        print('║Гру збережено. Ваш логін - ', nick, f', пароль - {'*'*len(password)}', sep='')
    else:
        print('║Гру не збережено.')
    space()

def print_menu():
    global run
    global dev
    if pswd != 0:
        auto_save()
    print('║')
    print("╠═")
    print("║Меню")
    print("╠═")
    print("║Здоров'я - ", health, ". Атака - ", atack_hero, ". Монети - ", coin, '.', sep='')
    print("╠═")
    print("║1. Локації.")
    print("║2. Пошукати щось корисне поблизу.")
    print("║3. Рівень героя.")
    print("║4. Перевірити інвентар.")
    print("║5. Відкрити магазин.")
    print("║6. Казино.")
    print("║7. Зберегти гру.")
    print("║8. Завантажити гру.")
    print("║9. Вийти з гри.")
    print("╠═")
    menu = input("╠ ")
    if menu == '1':
        location()
    elif menu == '2':
        find()
    elif menu == '3':
        hero_level()
    elif menu == '4':
        check_inventory()
    elif menu == '5':
        shop()
    elif menu == '6':
        lotery()
    elif menu == '7':
        save_game()
    elif menu == '8':
        load_game()
    elif menu == '9':
        run = False
    elif menu == '52':
        dev = True
        print('║[Режим розробника увімкнено]')
    else:
        print('║?')
        print_menu()


for k in range(int(len(heroes) / 4)):
    print('║', k + 1, '.', heroes[4 * k], ' - ', heroes[4 * k + 1], '. Атака - ', heroes[4 * k + 2], ", здоров'я - ",
          heroes[4 * k + 3], sep='')
numh = int(input("║Введіть номер героя: "))
hero = heroes[4 * (numh - 1)]
max_health = heroes[4 * numh - 1]
health = max_health
atack_hero = heroes[4 * numh - 2]
print('║')
print('║ Вибраний герой -', hero)
print('╠═')
#for i in range(4):
#    add_random_item()
# print(players)
print_menu()

while run:
    print_menu()