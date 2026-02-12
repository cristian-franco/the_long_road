import random

class Character:
    def __init__(self):
        with open("data/names.txt") as f:
            names = f.read().splitlines()


        self.playerName = random.choice(names)
        self.playerHP = self.playerHPMax = random.randint(1, 10)
        self.playerMP = self.playerMPMax = random.randint(1, 10)
        self.strength_score = 15
        self.inventory_list = []

    def attack(self, enemy):
        print(self.playerName + "attacking...")

        # random number generation
        ac_roll = random.randint(1, 20)

        # compare to enemy AC
        if ac_roll == 20:
            return True
        elif ac_roll > enemy.get_ac:
            return True
        else:
            return False

    def print_stats(self):
        print(self.playerName + " stats:")
        print(
            f"Health: {self.playerHP}/{self.playerHPMax}\n"
            f"Mana: {self.playerMP}/{self.playerMPMax}"
        )