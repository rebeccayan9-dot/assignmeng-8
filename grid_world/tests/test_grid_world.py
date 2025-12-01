"""Unit tests for GridWorld class."""

import unittest
from grid_world.grid_world import GridWorld
from grid_world.position import Position


class TestGridWorld(unittest.TestCase):
    """Test cases for the GridWorld class."""

    def test_init_default(self):
        """Test grid world initialization with defaults."""
        world = GridWorld(10, 15)

        self.assertEqual(world.rows, 10)
        self.assertEqual(world.cols, 15)
        self.assertEqual(len(world.walls), 0)
        self.assertEqual(world.start, Position(0, 0))
        self.assertEqual(world.goal, Position(9, 14))

    def test_init_custom(self):
        """Test grid world initialization with custom values."""
        walls = {Position(5, 5), Position(5, 6)}
        start = Position(1, 1)
        goal = Position(8, 8)

        world = GridWorld(10, 15, walls=walls, start=start, goal=goal)

        self.assertEqual(world.rows, 10)
        self.assertEqual(world.cols, 15)
        self.assertEqual(len(world.walls), 2)
        self.assertEqual(world.start, start)
        self.assertEqual(world.goal, goal)

    def test_in_bounds(self):
        """Test boundary checking."""
        world = GridWorld(10, 15)

        # Valid positions
        self.assertTrue(world.in_bounds(Position(0, 0)))
        self.assertTrue(world.in_bounds(Position(9, 14)))
        self.assertTrue(world.in_bounds(Position(5, 7)))

        # Invalid positions
        self.assertFalse(world.in_bounds(Position(-1, 0)))
        self.assertFalse(world.in_bounds(Position(0, -1)))
        self.assertFalse(world.in_bounds(Position(10, 0)))
        self.assertFalse(world.in_bounds(Position(0, 15)))

    def test_passable(self):
        """Test passability checking."""
        walls = {Position(5, 5), Position(5, 6)}
        world = GridWorld(10, 15, walls=walls)

        # Passable positions
        self.assertTrue(world.passable(Position(0, 0)))
        self.assertTrue(world.passable(Position(5, 4)))

        # Wall positions
        self.assertFalse(world.passable(Position(5, 5)))
        self.assertFalse(world.passable(Position(5, 6)))

    def test_render(self):
        """Test grid rendering."""
        world = GridWorld(5, 5, walls={Position(2, 2)})
        output = world.render()

        # Check that output is a string
        self.assertIsInstance(output, str)

        # Check that it contains expected markers
        self.assertIn('S', output)  # Start
        self.assertIn('G', output)  # Goal
        self.assertIn('█', output)  # Wall

    def test_render_with_path(self):
        """Test grid rendering with path."""
        world = GridWorld(5, 5)
        path = [Position(0, 0), Position(0, 1), Position(0, 2)]
        output = world.render(path=path)

        # Check that output contains path marker
        self.assertIn('·', output)

    def test_render_with_agent(self):
        """Test grid rendering with agent."""
        world = GridWorld(5, 5)
        output = world.render(agent_pos=Position(2, 2))

        # Check that output contains agent marker
        self.assertIn('A', output)


if __name__ == "__main__":
    unittest.main()
