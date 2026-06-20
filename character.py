# This is a basic class to represent a generic rpg character

class Character:
    """A basic character with a name, hp and stats"""
    def __init__(self, name, charisma_stat, physical_stat, wisdom_stat, hit_points):
        self.name = name
        self.charisma_stat = charisma_stat
        self.physical_stat = physical_stat
        self.wisdom_stat = wisdom_stat
        self.hit_points = hit_points

    # Fuction to show HP
    def show_hit_points(self):
        return f"{self.name} has {self.hit_points} remaining Hit Points"

    # Show Stats
    def show_stats(self):
        return f"{self.name}'s base stats are: \n{self.charisma_stat} = Charisma\n{self.physical_stat} = Physical\n{self.wisdom_stat} = Wisdom"

# Test
# Instantiate a Character
test_character = Character("Bilbo", 11, 12, 13, 10)
print(test_character.show_hit_points())
print(test_character.show_stats())
