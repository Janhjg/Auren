import pytest
from Game.world.navigation import Navigation

class TestWorldNavigation:
    def test_get_distance(self):
        """Test Euclidean distance calculation."""
        p1 = (0, 0)
        p2 = (3, 4) # 3-4-5 triangle
        assert Navigation.get_distance(p1, p2) == 5.0

    def test_get_travel_time(self):
        """Test travel time based on SPEED."""
        from Game.data.constants import SPEED
        p1 = (0, 0)
        p2 = (10, 0)
        expected_time = 10.0 / SPEED
        assert Navigation.get_travel_time(p1, p2) == expected_time

    def test_move_towards_arrival(self):
        """Test movement when target is within range."""
        from Game.data.constants import SPEED
        start = (0, 0)
        target = (SPEED / 2, 0)
        # Should arrive exactly at target
        new_pos = Navigation.move_towards(start, target)
        assert new_pos == target

    def test_move_towards_step(self):
        """Test movement when target is far."""
        from Game.data.constants import SPEED
        start = (0, 0)
        target = (SPEED * 2, 0)
        new_pos = Navigation.move_towards(start, target)
        # Should move exactly SPEED units in target direction
        assert new_pos == (SPEED, 0)
