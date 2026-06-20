# This is a basic class to represent a generic rpg character

class Character:
    """A basic character with a name, hp and stats"""
    def __init__(self, name, hit_points, stats)
        self.name = name
        self.hit_points = hit_points
        self.stats = stats

    # Fuction to show name and HP
    def description(self):
        return f"Name = {self.name}, HP = {self.hit_points}"

