"""
PuzzlePaths: An extensible puzzle solver framework

This module contains the BfsSolver, which finds solutions to puzzles
using breadth-first search strategy.
"""

from __future__ import annotations

from a2_pyta_config import pyta_config_solver, python_ta

from puzzle import Puzzle
from solver import Solver
from adts import Queue


class BfsSolver(Solver):
    """
    A puzzle solver that uses breadth-first search strategy.

    This solver explores puzzle states level by level, guaranteeing that
    the shortest solution path will be found.
    """

    def _solve(self, puzzle: Puzzle) -> list[Puzzle]:
        """
        Find a solution path using breadth-first search.

        Returns the shortest list of puzzle states from the initial state to a solved state,
        or an empty list if no solution exists.
        """
        queue = Queue()
        queue.enqueue((puzzle, [puzzle]))
        visited = self.visited_states

        while not queue.is_empty():
            current_puzzle, path = queue.dequeue()

            if current_puzzle.is_solved():
                return path
            self._solver_helper(current_puzzle, path, queue, visited)

        return []

    def _solver_helper(self, current_puzzle: Puzzle, path: list[Puzzle],
                      queue: Queue, visited: set[str]) -> None:
        """
        Helper method to process extensions of the current puzzle state.

        Adds valid, unvisited extensions to the queue for further exploration.
        """
        if str(current_puzzle) not in visited:
            visited.add(str(current_puzzle))

            for extension in current_puzzle.extensions():
                if str(extension) not in visited and not extension.fail_fast():
                    queue.enqueue((extension, path + [extension]))


if __name__ == "__main__":
    CHECK_PYTA = True
    if CHECK_PYTA:
        python_ta.check_all(config=pyta_config_solver)
