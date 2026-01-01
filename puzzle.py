"""
PuzzlePaths: An extensible puzzle solver framework

This module contains the abstract Puzzle class that provides the foundation
for implementing various puzzle types.
"""

from __future__ import annotations


class Puzzle:
    """
    An abstract base class for full-information puzzles.

    A puzzle may be solved, unsolved, or unsolvable. Subclasses must implement
    the abstract methods to define specific puzzle behaviors.
    """

    def is_solved(self) -> bool:
        """
        Return True if this Puzzle is in a solved state.

        This is an abstract method that must be implemented in a subclass.
        """
        raise NotImplementedError

    def extensions(self) -> list[Puzzle]:
        """
        Return a list of puzzle states reachable from the current state.

        Each extension represents a single legal move from this puzzle's current state.
        Returns an empty list if no states are reachable.

        This is an abstract method that must be implemented in a subclass.
        """
        raise NotImplementedError

    def fail_fast(self) -> bool:
        """
        Return True if this Puzzle can never be solved.

        Override this in a subclass where unsolvable states can be efficiently detected.
        Default implementation returns False.
        """
        return False
