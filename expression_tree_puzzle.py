"""
PuzzlePaths: An extensible puzzle solver framework

This module contains the ExpressionTreePuzzle class, which represents
a puzzle based on evaluating arithmetic expression trees with variables.
"""

from __future__ import annotations

from a2_pyta_config import python_ta, check_contracts, pyta_config_et_puzzle
from expression_tree import ExprTree
from puzzle import Puzzle


@check_contracts
class ExpressionTreePuzzle(Puzzle):
    """
    An expression tree puzzle where variables must be assigned values
    to make the expression evaluate to a target value.

    Public Attributes:
    - variables: dictionary mapping variable names (str) to their values (int).
      A variable is considered "unassigned" if it has a value of 0.
    - target: the target value for the expression tree to evaluate to

    Private Attributes:
    - _tree: the expression tree to be evaluated

    Representation Invariants:
    - variables contains a key for each variable appearing in _tree
    - all(v in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] for v in self.variables.values())
    """
    _tree: ExprTree
    variables: dict[str, int]
    target: int

    def __init__(self, tree: ExprTree, target: int) -> None:
        """
        Create a new expression tree puzzle with the given expression tree and target value.

        The variables are initialized using the tree's populate_lookup method.

        Preconditions:
        - not tree.is_empty()

        >>> puz = ExpressionTreePuzzle(ExprTree('a', []), 4)
        >>> puz.variables
        {'a': 0}
        >>> puz.target
        4
        """
        self.variables = {}
        tree.populate_lookup(self.variables)
        self._tree = tree
        self.target = target

    def is_solved(self) -> bool:
        """
        Return True if this ExpressionTreePuzzle is solved.

        The puzzle is solved when all variables have been assigned a non-zero
        value and the expression tree evaluates to the target value.

        >>> exp_t = ExprTree('+', [ExprTree('a', []), ExprTree('b', [])])
        >>> puz = ExpressionTreePuzzle(exp_t, 7)
        >>> puz.is_solved()
        False
        >>> puz.variables['a'] = 7
        >>> puz.is_solved()
        False
        >>> puz.variables['a'] = 5
        >>> puz.variables['b'] = 2
        >>> puz.is_solved()
        True
        """
        for var in self.variables:
            if self.variables[var] == 0:
                return False

        return self._tree.eval(self.variables) == self.target

    def __str__(self) -> str:
        """
        Return a string representation of this ExpressionTreePuzzle.

        The first line shows the dictionary of variables and the
        second line shows the algebraic equation represented by the puzzle.

        >>> exprt = ExprTree('+', [ExprTree('*', \
                                            [ExprTree('a', []), \
                                             ExprTree('+', [ExprTree('b', []), \
                                                            ExprTree(6, []), \
                                                            ExprTree(6, []), \
                                                           ])]), \
                                   ExprTree(5, [])])
        >>> puz = ExpressionTreePuzzle(exprt, 61)
        >>> print(puz)
        {'a': 0, 'b': 0}
        ((a * (b + 6 + 6)) + 5) = 61
        """
        x = str(self._tree)
        return f'{self.variables}\n{x} = {self.target}'

    def extensions(self) -> list[ExpressionTreePuzzle]:
        """
        Return the list of legal extensions of this ExpressionTreePuzzle.

        A legal extension is a new ExpressionTreePuzzle with the same tree and target,
        where a single currently unassigned variable is assigned a value in the range 1-9.

        A copy of the expression tree and variables dictionary is used in each extension
        to avoid unintended aliasing.

        >>> exp_t = ExprTree('a', [])
        >>> puz = ExpressionTreePuzzle(exp_t, 7)
        >>> exts_of_puz = puz.extensions()
        >>> len(exts_of_puz)
        9
        >>> exts_of_an_ext = exts_of_puz[0].extensions()
        >>> len(exts_of_an_ext)
        0
        >>> exp_t = ExprTree('+', [ExprTree('a', []), ExprTree('b', [])])
        >>> puz = ExpressionTreePuzzle(exp_t, 8)
        >>> exts_of_puz = puz.extensions()
        >>> len(exts_of_puz)
        18
        >>> exts_of_an_ext = exts_of_puz[0].extensions()
        >>> len(exts_of_an_ext)
        9
        >>> any({'a': 1, 'b': 1} == puz_ext.variables for puz_ext in exts_of_an_ext)
        True
        """
        extensions_list = []

        # Find all unassigned variables (value == 0)
        unassigned_vars = [v for v, val in self.variables.items() if val == 0]

        # For each unassigned variable, create 9 new puzzles with values 1-9
        for var in unassigned_vars:
            for value in range(1, 10):
                # Create a deep copy of the puzzle
                new_puzzle = ExpressionTreePuzzle(self._tree.copy(), self.target)

                # Create a new variables dictionary with the updated value
                new_puzzle.variables = self.variables.copy()
                new_puzzle.variables[var] = value

                extensions_list.append(new_puzzle)

        return extensions_list

    def fail_fast(self) -> bool:
        """
        Return True if this ExpressionTreePuzzle can be quickly determined to
        have no solution.

        This optimization checks if a puzzle with one unassigned variable can reach
        the target value by testing the extreme values (1 and 9). If the target
        is outside this range, the puzzle is unsolvable.

        >>> exp_t = ExprTree('+', [ \
                ExprTree('*', [ExprTree(2, []), ExprTree('a', [])]), \
                ExprTree('b', [])])
        >>> puz = ExpressionTreePuzzle(exp_t, 8)
        >>> puz.variables['a'] = 5
        >>> puz.fail_fast()
        True
        >>> puz = ExpressionTreePuzzle(ExprTree('*', [ \
                ExprTree(2, []), ExprTree('a', []), ExprTree('b', []), \
                ExprTree('c', [])]),9)
        >>> puz.fail_fast()
        False
        """
        # Identify unassigned variables
        unassigned_vars = {v for v, value in self.variables.items() if value == 0}

        # Only check fail fast when there's exactly one unassigned variable
        if len(unassigned_vars) > 1:
            return False

        if len(unassigned_vars) == 1:
            var = unassigned_vars.pop()

            # Evaluate the expression with the variable at its minimum (1)
            self.variables[var] = 1
            eval_at_1 = self._tree.eval(self.variables)

            # Evaluate the expression with the variable at its maximum (9)
            self.variables[var] = 9
            eval_at_9 = self._tree.eval(self.variables)

            # Check if the target is within the achievable range
            if not min(eval_at_1, eval_at_9) <= self.target <= max(eval_at_1, eval_at_9):
                return True

            # Restore the variable to unassigned state
            self.variables[var] = 0

        return False


if __name__ == "__main__":
    CHECK_PYTA = True
    if CHECK_PYTA:
        python_ta.check_all(config=pyta_config_et_puzzle)
