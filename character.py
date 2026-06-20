# This is a basic class to represent a generic rpg character
# for now I am basing this of the riz, wiz, fiz 3 stat character
# but I will be using the d20 based system where stats create modifiers

import math

class Character:
    """A basic character with a name, hp and stats"""
    def __init__(self, name, charisma_stat, physical_stat, wisdom_stat, hit_points):
        self.name = name
        self.charisma_stat = charisma_stat
        self.physical_stat = physical_stat
        self.wisdom_stat = wisdom_stat
        self.hit_points = hit_points

        #ability scores calculated from stats
        self.charisma_modifier = math.floor((int(charisma_stat) - 10) / 2)
        self.physical_modifier = math.floor((int(physical_stat) - 10) / 2)
        self.wisdom_modifier = math.floor((int(wisdom_stat) - 10) / 2)

    # Fuction to show HP
    def show_hit_points(self):
        return f"{self.name} has {self.hit_points} remaining Hit Points"

    # Show Stats
    def show_stats(self):
        return f"{self.name}'s base stats are: \n{self.charisma_stat} = Charisma\n{self.physical_stat} = Physical\n{self.wisdom_stat} = Wisdom"

    # test-modifiers
    def show_modifiers(self):
        return f"{self.name}'s Modifiers are:\nCHA = {self.charisma_modifier}\nPHYS = {self.physical_modifier}\nWIS = {self.wisdom_modifier}"

# Test
# Instantiate a Character
test_character = Character("Bilbo", 18, 12, 13, 10)
print(test_character.show_hit_points())
print(test_character.show_stats())
print(test_character.show_modifiers())

