"""Unit tests for Pathfinder class using BFS."""

import unittest
from grid_world.grid_world import GridWorld
from grid_world.position import Position
from grid_world.path import Pathfinder


class TestPathfinder(unittest.TestCase):
    """Test cases for the Pathfinder class."""

    def test_simple_path(self):
        """Test finding a simple path with no obstacles."""
        world = GridWorld(5, 5)
        pathfinder = Pathfinder(world)

        start = Position(0, 0)
        goal = Position(2, 2)
        path = pathfinder.find_path(start, goal)

        self.assertIsNotNone(path)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], goal)
        self.assertGreater(pathfinder.expanded, 0)

    def test_path_length(self):
        """Test that BFS finds shortest path."""
        world = GridWorld(5, 5)
        pathfinder = Pathfinder(world)

        start = Position(0, 0)
        goal = Position(2, 2)
        path = pathfinder.find_path(start, goal)

        # Manhattan distance is 4, so shortest path should be 5 (including start)
        self.assertEqual(len(path), 5)

    def test_path_with_obstacle(self):
        """Test finding path around an obstacle."""
        # Create a wall
        walls = {Position(1, 1)}
        world = GridWorld(5, 5, walls=walls)
        pathfinder = Pathfinder(world)

        start = Position(0, 0)
        goal = Position(2, 2)
        path = pathfinder.find_path(start, goal)

        self.assertIsNotNone(path)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], goal)

        # Path should not go through wall
        self.assertNotIn(Position(1, 1), path)

    def test_no_path(self):
        """Test when no path exists."""
        # Create walls that completely block the goal
        walls = {
            Position(1, 0),
            Position(1, 1),
            Position(1, 2),
            Position(0, 1),
            Position(2, 1),
        }
        world = GridWorld(5, 5, walls=walls, start=Position(0, 0), goal=Position(1, 1))
        pathfinder = Pathfinder(world)

        path = pathfinder.find_path(world.start, world.goal)

        self.assertIsNone(path)

    def test_start_equals_goal(self):
        """Test when start and goal are the same."""
        world = GridWorld(5, 5)
        pathfinder = Pathfinder(world)

        start = Position(2, 2)
        goal = Position(2, 2)
        path = pathfinder.find_path(start, goal)

        self.assertIsNotNone(path)
        self.assertEqual(len(path), 1)
        self.assertEqual(path[0], start)

    def test_start_is_wall(self):
        """Test when start position is a wall."""
        walls = {Position(0, 0)}
        world = GridWorld(5, 5, walls=walls)
        pathfinder = Pathfinder(world)

        path = pathfinder.find_path(Position(0, 0), Position(2, 2))

        self.assertIsNone(path)

    def test_goal_is_wall(self):
        """Test when goal position is a wall."""
        walls = {Position(2, 2)}
        world = GridWorld(5, 5, walls=walls)
        pathfinder = Pathfinder(world)

        path = pathfinder.find_path(Position(0, 0), Position(2, 2))

        self.assertIsNone(path)

    def test_out_of_bounds_start(self):
        """Test when start is out of bounds."""
        world = GridWorld(5, 5)
        pathfinder = Pathfinder(world)

        path = pathfinder.find_path(Position(-1, 0), Position(2, 2))

        self.assertIsNone(path)

    def test_out_of_bounds_goal(self):
        """Test when goal is out of bounds."""
        world = GridWorld(5, 5)
        pathfinder = Pathfinder(world)

        path = pathfinder.find_path(Position(0, 0), Position(10, 10))

        self.assertIsNone(path)

    def test_expanded_count(self):
        """Test that expanded count is tracked."""
        world = GridWorld(5, 5)
        pathfinder = Pathfinder(world)

        # Initially should be 0
        self.assertEqual(pathfinder.expanded, 0)

        path = pathfinder.find_path(Position(0, 0), Position(2, 2))

        # After search, should be greater than 0
        self.assertGreater(pathfinder.expanded, 0)

    def test_expanded_count_reset(self):
        """Test that expanded count resets on new search."""
        world = GridWorld(5, 5)
        pathfinder = Pathfinder(world)

        # First search
        pathfinder.find_path(Position(0, 0), Position(2, 2))
        first_count = pathfinder.expanded

        # Second search
        pathfinder.find_path(Position(0, 0), Position(4, 4))
        second_count = pathfinder.expanded

        # Counts should be different (second search is longer)
        self.assertNotEqual(first_count, second_count)

    def test_complex_maze(self):
        """Test pathfinding in a more complex maze."""
        # Create a maze with multiple walls
        walls = set()
        for r in range(1, 4):
            walls.add(Position(r, 2))
        walls.add(Position(0, 2))

        world = GridWorld(5, 6, walls=walls)
        pathfinder = Pathfinder(world)

        start = Position(0, 0)
        goal = Position(0, 4)
        path = pathfinder.find_path(start, goal)

        self.assertIsNotNone(path)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], goal)

        # Verify path doesn't go through walls
        for pos in path:
            self.assertNotIn(pos, walls)


if __name__ == "__main__":
    unittest.main()
