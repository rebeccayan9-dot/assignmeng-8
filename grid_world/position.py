"""Position class for grid world navigation."""


class Position:
    """Represents a position in a 2D grid.

    Attributes:
        row: The row index (y-coordinate)
        col: The column index (x-coordinate)
    """

    def __init__(self, row: int, col: int):
        """Initialize a position with row and column.

        Args:
            row: The row index
            col: The column index
        """
        self.row = row
        self.col = col

    def neighbors_4(self) -> list['Position']:
        """Get the 4 cardinal direction neighbors (up, down, left, right).

        Returns:
            List of 4 neighbor positions
        """
        return [
            Position(self.row - 1, self.col),  # up
            Position(self.row + 1, self.col),  # down
            Position(self.row, self.col - 1),  # left
            Position(self.row, self.col + 1),  # right
        ]

    def __eq__(self, other: object) -> bool:
        """Check equality with another position.

        Args:
            other: Another object to compare with

        Returns:
            True if positions are equal, False otherwise
        """
        if not isinstance(other, Position):
            return False
        return self.row == other.row and self.col == other.col

    def __hash__(self) -> int:
        """Return hash of position for use in sets and dicts.

        Returns:
            Hash value based on row and col
        """
        return hash((self.row, self.col))

    def __repr__(self) -> str:
        """Return string representation of position.

        Returns:
            String representation
        """
        return f"Position({self.row}, {self.col})"
