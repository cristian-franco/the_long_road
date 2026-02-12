import random
from game.character import Character


class PlayerCharacter(Character):
    def __init__(self):
        super().__init__()
        self.playerHP = self.playerHPMax = random.randint(1, 20)
        self.playerMP = self.playerMPMax = random.randint(1, 20)
        self.strength_score = 15
        self.inventory_list = []
