"""Unit tests for Position class."""

import unittest
from grid_world.position import Position


class TestPosition(unittest.TestCase):
    """Test cases for the Position class."""

    def test_init(self):
        """Test position initialization."""
        pos = Position(3, 5)
        self.assertEqual(pos.row, 3)
        self.assertEqual(pos.col, 5)

    def test_neighbors_4(self):
        """Test getting 4 cardinal neighbors."""
        pos = Position(5, 5)
        neighbors = pos.neighbors_4()

        self.assertEqual(len(neighbors), 4)
        self.assertIn(Position(4, 5), neighbors)  # up
        self.assertIn(Position(6, 5), neighbors)  # down
        self.assertIn(Position(5, 4), neighbors)  # left
        self.assertIn(Position(5, 6), neighbors)  # right

    def test_equality(self):
        """Test position equality."""
        pos1 = Position(3, 5)
        pos2 = Position(3, 5)
        pos3 = Position(3, 6)

        self.assertEqual(pos1, pos2)
        self.assertNotEqual(pos1, pos3)
        self.assertNotEqual(pos1, "not a position")

    def test_hash(self):
        """Test position hashing."""
        pos1 = Position(3, 5)
        pos2 = Position(3, 5)
        pos3 = Position(3, 6)

        # Same positions should have same hash
        self.assertEqual(hash(pos1), hash(pos2))

        # Positions should be usable in sets
        pos_set = {pos1, pos2, pos3}
        self.assertEqual(len(pos_set), 2)

    def test_repr(self):
        """Test string representation."""
        pos = Position(3, 5)
        self.assertEqual(repr(pos), "Position(3, 5)")


if __name__ == "__main__":
    unittest.main()
