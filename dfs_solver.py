"""
PuzzlePaths: An extensible puzzle solver framework

This module contains the DfsSolver, which finds solutions to puzzles
using depth-first search strategy.
"""
from __future__ import annotations
from a2_pyta_config import pyta_config_solver, python_ta

from puzzle import Puzzle
from solver import Solver


class DfsSolver(Solver):
    """
    A puzzle solver that uses depth-first search strategy.

    This solver explores puzzle states by going as deep as possible down each branch
    before backtracking. It uses recursion to traverse the search tree.
    """

    def _solve(self, puzzle: Puzzle) -> list[Puzzle]:
        """
        Find a solution path using depth-first search.

        Returns a list of puzzle states from the initial state to a solved state,
        or an empty list if no solution exists.
        """
        path = []

        # Skip if this state has already been visited
        if str(puzzle) in self.visited_states:
            return []
        self.visited_states.add(str(puzzle))

        # Skip if this puzzle is determined to be unsolvable
        if puzzle.fail_fast():
            return []

        # Check if we've found a solution
        if puzzle.is_solved():
            return [puzzle]

        # Recursively explore extensions
        for extension in puzzle.extensions():
            path.extend(self._solve(extension))

            if path != []:
                path = [puzzle] + path
                break

        return path


if __name__ == "__main__":
    CHECK_PYTA = True
    if CHECK_PYTA:
        python_ta.check_all(config=pyta_config_solver)
