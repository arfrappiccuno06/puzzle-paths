"""
PuzzlePaths: An extensible puzzle solver framework

This module contains the abstract Solver class that provides the interface
for finding solutions to puzzles step by step.
"""

from __future__ import annotations
from a2_pyta_config import python_ta, pyta_config_solver

from puzzle import Puzzle


class Solver:
    """
    An abstract solver for full-information puzzles.

    This class provides the interface for solving puzzles and tracking visited states
    to avoid redundant exploration.

    Attributes:
    - visited_states: a set of string representations of puzzle states that have been visited.
      Clients can add states to this set before calling solve to exclude certain states
      from consideration. The set is automatically populated during solving and cleared
      at the end of solve().
    """

    visited_states: set[str]

    def __init__(self) -> None:
        """
        Initialize this Solver with an empty set of visited states.
        """
        self.visited_states = set()

    def solve(self, puzzle: Puzzle) -> list[Puzzle]:
        """
        Return a list of puzzle states representing a path to a solution.

        The first element in the list is the input puzzle, and each subsequent element
        represents one step closer to a solution. The last element should be in a
        solved state.

        Before returning, this method resets visited_states to an empty set.
        Clients may add string representations of puzzle states to visited_states
        before calling solve to exclude those states from consideration.

        Returns an empty list if the puzzle has no solution.
        """
        rslt = self._solve(puzzle)
        self.visited_states = set()
        return rslt

    def _solve(self, puzzle: Puzzle) -> list[Puzzle]:
        """
        Private helper method for solve. See solve() docstring for details.

        This is an abstract method that must be implemented in subclasses.
        """
        raise NotImplementedError


if __name__ == "__main__":
    CHECK_PYTA = True
    if CHECK_PYTA:
        python_ta.check_all(config=pyta_config_solver)
