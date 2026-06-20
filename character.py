# This is a basic class to represent a generic rpg character

class Character:
    """A basic character with a name, hp and stats"""
    def __init__(self, name, hit_points):
        self.name = name
        self.hit_points = hit_points

    # Fuction to show HP
    def show_hit_points(self):
        return f"{self.name} has {self.hit_points} remaining Hit Points"

# Test
# Instantiate a Character
test_character = Character("Bilbo", 10)
print(test_character.show_hit_points())
