import math
from Game.data.constants import SPEED

class Navigation:
    """
    Deterministic Euclidean movement system.
    """
    @staticmethod
    def get_distance(p1: tuple, p2: tuple) -> float:
        """Calculates Euclidean distance between two points."""
        return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

    @staticmethod
    def get_travel_time(p1: tuple, p2: tuple) -> float:
        """Calculates travel time in ticks based on SPEED."""
        dist = Navigation.get_distance(p1, p2)
        return dist / SPEED

    @staticmethod
    def move_towards(current: tuple, target: tuple) -> tuple:
        """
        Calculates the new position after moving one tick towards target.
        """
        dist = Navigation.get_distance(current, target)
        if dist <= SPEED:
            return target
        
        ratio = SPEED / dist
        new_x = current[0] + (target[0] - current[0]) * ratio
        new_y = current[1] + (target[1] - current[1]) * ratio
        return (new_x, new_y)
