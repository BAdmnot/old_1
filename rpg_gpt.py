import random
import time


class Player:
    def __init__(self, name, health, attack, defense):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.inventory = []

    def is_alive(self):
        return self.health > 0

    def take_damage(self, damage):
        self.health -= damage
        print(self.name, "отримав {damage} пошкоджень, здоров'я: {self.health}")

    def heal(self, amount):
        self.health += amount
        print("{self.name} відновив {amount} здоров'я, здоров'я: {self.health}")

    def attack_enemy(self, enemy):
        damage = max(self.attack - enemy.defense, 0)
        print(f"{self.name} атакує {enemy.name} і завдає {damage} пошкоджень.")
        enemy.take_damage(damage)

    def add_to_inventory(self, item):
        self.inventory.append(item)
        print(f"{item} додано до інвентарю!")

    def use_item(self):
        if not self.inventory:
            print("Інвентар порожній! Нічого не можна використати.")
            return
        print("\nВаш інвентар:")
        for idx, item in enumerate(self.inventory, 1):
            print(f"{idx}. {item}")
        choice = int(input("Виберіть предмет для використання (введіть номер): "))
        if 1 <= choice <= len(self.inventory):
            item = self.inventory.pop(choice - 1)
            if item == "Зілля здоров'я":
                self.heal(30)
            else:
                print(f"{item} не можна використовувати.")
        else:
            print("Невірний вибір!")


class Enemy:
    def __init__(self, name, health, attack, defense):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense

    def is_alive(self):
        return self.health > 0

    def take_damage(self, damage):
        self.health -= damage
        print(f"{self.name} отримав {damage} пошкоджень, здоров'я: {self.health}")

    def attack_player(self, player):
        damage = max(self.attack - player.defense, 0)
        print(f"{self.name} атакує {player.name} і завдає {damage} пошкоджень.")
        player.take_damage(damage)


def print_menu():
    print("\n╔════════════════════════════════════════════════╗")
    print("║               Темний Ліс: Меню                ║")
    print("╠════════════════════════════════════════════════╣")
    print("║ 1. Вийти вглиб лісу.                          ║")
    print("║ 2. Пошукати щось корисне.                     ║")
    print("║ 3. Поспілкуватись з лісовим духом.             ║")
    print("║ 4. Перевірити інвентар.                       ║")
    print("║ 5. Використати предмет з інвентаря.            ║")
    print("║ 6. Вийти з гри.                               ║")
    print("╚════════════════════════════════════════════════╝")


def start_game():
    print("╔════════════════════════════════════════════════╗")
    print("║         Вітаємо у грі 'Темний Ліс'!             ║")
    print("╚════════════════════════════════════════════════╝")
    name = input("Введіть ім'я вашого героя: ")
    player = Player(name, 100, 20, 5)

    print("\nЛіс темний і таємничий. Ви прокидаєтесь на галявині.")
    print("Ваше завдання — знайти вихід з лісу. Але будьте обережні, вас чекають небезпеки!")

    while player.is_alive():
        print_menu()
        choice = input("Що ви хочете зробити? (1/2/3/4/5/6): ")

        if choice == "1":
            print("\nВи вирушили в глиб лісу і натрапили на чудовисько!")
            enemy = random.choice([Enemy("Лісовий монстр", 50, 15, 3),
                                   Enemy("Темний привид", 30, 10, 2)])
            battle(player, enemy)

        elif choice == "2":
            print("\nВи знайшли трави для відновлення здоров'я! Ви отримуєте зілля здоров'я.")
            player.add_to_inventory("Зілля здоров'я")

        elif choice == "3":
            print("\nЛісовий дух розповідає вам про таємниці лісу, даючи підказку щодо подальших кроків.")
            print("Він попереджає вас про небезпеки попереду.")

        elif choice == "4":
            if player.inventory:
                print("\nВаш інвентар:")
                for idx, item in enumerate(player.inventory, 1):
                    print(f"{idx}. {item}")
            else:
                print("Ваш інвентар порожній.")

        elif choice == "5":
            player.use_item()

        elif choice == "6":
            print("Дякуємо за гру! До нових зустрічей!")
            break

        else:
            print("Невірний вибір! Спробуйте ще раз.")

        if not player.is_alive():
            print("Ваш герой загинув. Кінець гри!")
            break


def battle(player, enemy):
    while player.is_alive() and enemy.is_alive():
        print("\n--- Битва ---")
        print(f"{player.name}: {player.health} HP")
        print(f"{enemy.name}: {enemy.health} HP")
        print("╔════════════════════════════════════════════╗")
        print("║ 1. Атакувати                               ║")
        print("║ 2. Ухилитись                               ║")
        print("║ 3. Використати предмет з інвентаря         ║")
        print("╚════════════════════════════════════════════╝")
        choice = input("Ваш вибір: ")

        if choice == "1":
            player.attack_enemy(enemy)
        elif choice == "2":
            print(f"{player.name} ухиляється від атаки {enemy.name}.")
        elif choice == "3":
            player.use_item()

        if enemy.is_alive():
            enemy.attack_player(player)

    if player.is_alive():
        print(f"{player.name} переміг у битві!")
    else:
        print(f"{player.name} загинув у битві.")


if __name__ == "__main__":
    start_game()
