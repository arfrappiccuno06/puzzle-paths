# PuzzlePaths

An extensible Python framework for solving various types of puzzles using graph search algorithms.

## Overview

PuzzlePaths is a generic puzzle-solving framework that uses depth-first search (DFS) and breadth-first search (BFS) algorithms to find solutions to different types of puzzles. The framework is designed with extensibility in mind, making it easy to add new puzzle types.

## Features

- **Multiple Search Strategies**
  - Depth-First Search (DFS) solver
  - Breadth-First Search (BFS) solver for optimal solutions

- **Built-in Puzzle Types**
  - **Expression Tree Puzzle**: Assign values to variables to make an arithmetic expression evaluate to a target value
  - **Word Ladder Puzzle**: Transform one word into another by changing one letter at a time

- **Extensible Architecture**
  - Easy to add new puzzle types by extending the `Puzzle` base class
  - Customizable fail-fast optimizations for pruning unsolvable states

## Project Structure

```
.
├── puzzle.py                   # Abstract base class for all puzzles
├── solver.py                   # Abstract solver interface
├── dfs_solver.py              # Depth-first search implementation
├── bfs_solver.py              # Breadth-first search implementation
├── expression_tree.py         # Expression tree data structure
├── expression_tree_puzzle.py  # Expression tree puzzle implementation
├── word_ladder_puzzle.py      # Word ladder puzzle implementation
├── adts.py                    # Stack and Queue data structures
└── README.md                  # This file
```

## Usage

### Solving an Expression Tree Puzzle

```python
from expression_tree import ExprTree
from expression_tree_puzzle import ExpressionTreePuzzle
from bfs_solver import BfsSolver

# Create an expression tree: (a * b) + 5
tree = ExprTree('+', [
    ExprTree('*', [ExprTree('a', []), ExprTree('b', [])]),
    ExprTree(5, [])
])

# Create a puzzle with target value 17
puzzle = ExpressionTreePuzzle(tree, 17)

# Solve using BFS
solver = BfsSolver()
solution = solver.solve(puzzle)

# Print the solution path
for state in solution:
    print(state)
```

### Solving a Word Ladder Puzzle

```python
from word_ladder_puzzle import WordLadderPuzzle
from dfs_solver import DfsSolver

# Create a word ladder puzzle: transform "cold" to "warm"
puzzle = WordLadderPuzzle('cold', 'warm')

# Solve using DFS
solver = DfsSolver()
solution = solver.solve(puzzle)

# Print the solution path
for state in solution:
    print(state)
```

## Algorithm Details

### Depth-First Search (DFS)
- Explores puzzle states by going as deep as possible down each branch before backtracking
- Uses recursion to traverse the search tree
- May not find the shortest solution but uses less memory

### Breadth-First Search (BFS)
- Explores puzzle states level by level
- Guarantees finding the shortest solution path
- Uses a queue to track states to explore

## Adding Custom Puzzles

To create a new puzzle type:

1. Extend the `Puzzle` abstract class
2. Implement the required methods:
   - `is_solved()`: Return True if the puzzle is solved
   - `extensions()`: Return a list of reachable puzzle states
   - `fail_fast()` (optional): Return True if the puzzle is unsolvable

Example:

```python
from puzzle import Puzzle

class MyCustomPuzzle(Puzzle):
    def is_solved(self) -> bool:
        # Your implementation here
        pass

    def extensions(self) -> list[Puzzle]:
        # Your implementation here
        pass

    def fail_fast(self) -> bool:
        # Optional optimization
        return False
```

## Requirements

- Python 3.10+
- matplotlib (for expression tree visualization)
- networkx (for expression tree visualization)

## License

This project is available for personal and educational use.

## Author

Built as a demonstration of algorithm implementation and software design principles.
