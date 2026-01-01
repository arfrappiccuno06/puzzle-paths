"""
PuzzlePaths: An extensible puzzle solver framework

This module contains the WordLadderPuzzle class, which represents
a word transformation puzzle.
"""

from __future__ import annotations

import python_ta
from python_ta.contracts import check_contracts
from puzzle import Puzzle

# Constant for the set of letters used
LETTERS = 'abcdefghijklmnopqrstuvwxyz'


def load_words() -> set[str]:
    """
    Return the set of words stored in the file called words.txt.
    """
    with open('words', 'r') as words:
        return set(words.read().split())


@check_contracts
class WordLadderPuzzle(Puzzle):
    """
    A word-ladder puzzle where the goal is to transform one word into another
    by changing one letter at a time, with each intermediate step being a valid word.

    Public Attributes:
    - from_word: the initial word the puzzle begins with
    - to_word: the goal word the puzzle wants to change to
    - word_set: the set of all valid words that can be used in transformations

    Private Attributes:
    - _chars: a string of all possible characters that a word may consist of

    Representation Invariants:
    - len(from_word) == len(to_word)
    - self.from_word in self.word_set
    - self.to_word in self.word_set
    - all(word.islower() for word in self.word_set)
    """
    from_word: str
    to_word: str
    word_set: set[str]
    _chars: str

    def __init__(self, from_word: str, to_word: str,
                 word_set: set[str] | None = None) -> None:
        """
        Create a new word-ladder puzzle with the aim of transforming
        from_word to to_word using words in word_set, changing one
        character at each step.

        If word_set is None, the words are loaded using load_words.

        Preconditions:
        - len(from_word) == len(to_word)
        - from_word in word_set and to_word in word_set
        - all(word.islower() for word in word_set)
        """
        Puzzle.__init__(self)
        if word_set is None:
            word_set = load_words()

        (self.from_word, self.to_word, self.word_set) = (from_word,
                                                         to_word, word_set)
        self._chars = LETTERS

    def __eq__(self, other: WordLadderPuzzle) -> bool:
        """
        Return whether this WordLadderPuzzle is equivalent to other.

        Two WordLadderPuzzles are equal if they have equal
        from_word, to_word, and word_set attributes.

        >>> wl1 = WordLadderPuzzle('me', 'my', {'me', 'my', 'ma'})
        >>> wl2 = WordLadderPuzzle('me', 'my', {'me', 'my', 'mu'})
        >>> wl3 = WordLadderPuzzle('me', 'my', {'ma', 'me', 'my'})
        >>> wl1 == wl2
        False
        >>> wl1 == wl3
        True
        """
        return (self.to_word == other.to_word
                and self.from_word == other.from_word
                and self.word_set == other.word_set)

    def __str__(self) -> str:
        """
        Return a human-friendly string representing this WordLadderPuzzle's
        state in the format: from_word -> to_word

        >>> wl1 = WordLadderPuzzle('me', 'my', {'me', 'my', 'ma'})
        >>> wl2 = WordLadderPuzzle('me', 'my', {'me', 'my', 'mu'})
        >>> print(wl1)
        me -> my
        >>> print(wl2)
        me -> my
        """
        return f'{self.from_word} -> {self.to_word}'

    def is_solved(self) -> bool:
        """
        Return whether this WordLadderPuzzle is solved.

        The puzzle is solved when from_word is the same as to_word.

        >>> wl1 = WordLadderPuzzle('me', 'me', {'me', 'my'})
        >>> wl2 = WordLadderPuzzle('me', 'my', {'me', 'my'})
        >>> wl1.is_solved()
        True
        >>> wl2.is_solved()
        False
        """
        return self.from_word == self.to_word

    def extensions(self) -> list[WordLadderPuzzle]:
        """
        Return a list of WordLadderPuzzles that are one step away from this
        WordLadderPuzzle, where each extension's from_word differs by exactly
        one character and exists in the word_set.

        >>> wl1 = WordLadderPuzzle('me', 'my', {'me', 'be', 'my'})
        >>> wl2 = WordLadderPuzzle('be', 'my', {'me', 'be', 'my'})
        >>> wl3 = WordLadderPuzzle('my', 'my', {'me', 'be', 'my'})

        # ensure wl1.extensions() contains both wl2 and wl3
        >>> wl1_extensions = wl1.extensions()
        >>> wl2 in wl1_extensions and wl3 in wl1_extensions
        True

        # ensure wl1.extensions() contains no other WordLadderPuzzles
        >>> len(wl1_extensions) == 2
        True
        """
        final = []
        extensions = self._one_steps()

        # Create a word ladder puzzle for each valid one-step transformation
        for word in extensions:
            puzzle = WordLadderPuzzle(word, self.to_word, self.word_set)
            final.append(puzzle)

        return final

    def _one_steps(self) -> list[str]:
        """
        Return a list of strings from word_set that differ from from_word
        by substituting a single character.

        >>> wl1 = WordLadderPuzzle('be', 'my', {'me', 'be', 'my'})
        >>> wl1._one_steps()
        ['me']
        """
        word = self.from_word
        return [word[:i] + c + word[i + 1:]
                for i in range(len(word))
                for c in self._chars
                if ((word[:i] + c + word[i + 1:] in self.word_set)
                    and c != word[i])]


if __name__ == '__main__':
    CHECK_PYTA = True
    if CHECK_PYTA:
        python_ta.check_all(config={
            'output-format': 'python_ta.reporters.HTMLReporter',
            'allowed-io': ['load_words'],
            'allowed-import-modules': ['doctest',
                                       'python_ta',
                                       'python_ta.contracts',
                                       'typing',
                                       '__future__',
                                       'puzzle',
                                       'adts',
                                       'solver'],
            'disable': ['E1136'],
            'max-attributes': 15
        })
