"""
PuzzlePaths: An extensible puzzle solver framework

This module contains the ExprTree class for representing and manipulating
arithmetic expression trees.
"""
from __future__ import annotations

import matplotlib.pyplot as plt
import networkx as nx

from a2_pyta_config import check_contracts, python_ta, pyta_config_et
from adts import Queue

# Constants for supported operators
OP_MULTIPLY = '*'
OP_ADD = '+'
OPERATORS = [OP_ADD, OP_MULTIPLY]

# Possible variable names: 'a', 'b', 'c', ... 'z'
VARIABLES = list('abcdefghijklmnopqrstuvwxyz')

# Possible values for constants
CONSTANTS = [1, 2, 3, 4, 5, 6, 7, 8, 9]


@check_contracts
class ExprTree:
    """
    A tree representing an arithmetic expression.

    This class supports operators (+ and *), variables, and integer constants.

    Private Attributes:
    - _root: The item stored at this tree's root, or None if the tree is empty
    - _subtrees: The list of all subtrees of this expression tree

    Representation Invariants:
    - not(self._root is None and self._subtrees)
    - all(not c.is_empty() for c in self._subtrees)
    - (self._root is None) or \
      (self._root in OPERATORS) or \
      (self._root in CONSTANTS) or \
      (self._root in VARIABLES)
    - (self._root in OPERATORS) or (not self._subtrees)
    """
    _root: None | str | int
    _subtrees: list[ExprTree]

    def __init__(self, root: None | str | int,
                 subtrees: list[ExprTree]) -> None:
        """
        Initialize a new ExprTree with the given root value and subtrees.

        If root is None, the tree is empty and subtrees must be an empty list.

        Preconditions:
        - not(root is None and subtrees)
        - all(not c.is_empty() for c in subtrees)
        - (root is None) or \
          (root in OPERATORS) or \
          (root in CONSTANTS) or \
          (root in VARIABLES)
        - (root in OPERATORS) or (not subtrees)

        >>> ExprTree(None, []).is_empty()
        True
        >>> constant1 = ExprTree(5, [])
        >>> variable1 = ExprTree('a', [])
        >>> sum_expr = ExprTree('+', [constant1, variable1])
        """
        self._root = root
        self._subtrees = subtrees

    def is_empty(self) -> bool:
        """
        Return whether this expression tree is empty.

        >>> t1 = ExprTree(None, [])
        >>> t1.is_empty()
        True
        >>> t2 = ExprTree(3, [])
        >>> t2.is_empty()
        False
        """
        return self._root is None

    def eval(self, lookup: dict[str, int]) -> int:
        """
        Evaluate this expression tree using the variable mappings in lookup.

        Raises ValueError if the tree is empty.

        Preconditions:
        - lookup contains all variables necessary to evaluate this expression tree
        - For every node in the tree: if node._root in OPERATORS then
          len(node._subtrees) >= 2

        >>> exp_t = ExprTree('+', [ExprTree(3, []), \
                                   ExprTree('*', [ExprTree('x', []), \
                                                  ExprTree('y', [])]), \
                                   ExprTree('x', [])])
        >>> look_up = {'x' : 7, 'y' : 3}
        >>> exp_t.eval(look_up)
        31
        >>> look_up = {}
        >>> exp_t.populate_lookup(look_up)
        >>> exp_t.eval(look_up)
        3
        """
        if self.is_empty():
            raise ValueError

        # Base case: leaf nodes (constants or variables)
        if self._subtrees == []:
            if self._root in VARIABLES:
                return lookup[self._root]
            elif self._root in CONSTANTS:
                return self._root
            else:
                return 0

        # Recursive case: operator nodes
        if self._root == '+':
            return sum(subtre.eval(lookup) for subtre in self._subtrees)
        else:  # self._root == '*'
            result = 1
            for subtree in self._subtrees:
                result = result * subtree.eval(lookup)
            return result

    def __str__(self) -> str:
        """
        Return a string representation of this expression tree.

        If an operator has less than 2 children, missing subtrees are
        represented with '_'.

        >>> exp_t = ExprTree('+', [ExprTree('a', []), \
                                   ExprTree('b', []), \
                                   ExprTree(3, [])])
        >>> print(exp_t)
        (a + b + 3)
        >>> exp_t = ExprTree(None, [])
        >>> print(exp_t)
        ()
        >>> exp_t = ExprTree(5, [])
        >>> print(exp_t)
        5
        >>> exp_t = ExprTree('+', [])
        >>> print(exp_t)
        (_ + _)
        >>> exp_t = ExprTree('+', [ExprTree(7, [])])
        >>> print(exp_t)
        (7 + _)
        >>> exp_t = ExprTree('+', [ExprTree('*', [ExprTree(7, []), \
                                                  ExprTree('+', \
                                                           [ExprTree(6, []), \
                                                           ExprTree(6, [])] \
                                                          )]), \
                                   ExprTree(5, [])])
        >>> print(exp_t)
        ((7 * (6 + 6)) + 5)
        >>> exp_t = ExprTree('+', [ExprTree(3, []), \
                                   ExprTree('*', [ExprTree('x', []), \
                                                  ExprTree('y', [])]), \
                                   ExprTree('x', [])])
        >>> print(exp_t)
        (3 + (x * y) + x)
        """
        if self._root is None:
            return '()'

        if self._root in CONSTANTS or self._root in VARIABLES:
            return str(self._root)

        # Operator nodes
        subtree_strs = [str(subtre) for subtre in self._subtrees]

        # Ensure at least two children by adding '_' placeholders
        while len(subtree_strs) < 2:
            subtree_strs.append('_')

        separator = f' {self._root} '
        return f"({separator.join(subtree_strs)})"

    def __eq__(self, other: ExprTree) -> bool:
        """
        Return whether this ExprTree is equivalent to other.

        Two expression trees are equivalent if their roots are equal
        and their subtrees are all equal.

        >>> t1 = ExprTree(5, [])
        >>> t1 == ExprTree(5, [])
        True
        >>> t2 = ExprTree('*', [ExprTree(5, []), ExprTree(2, [])])
        >>> t2 == ExprTree('*', [ExprTree(5, []), ExprTree(2, [])])
        True
        >>> t2 == ExprTree('*', [ExprTree(2, []), ExprTree(5, [])])
        False
        """
        if self.is_empty():
            return other.is_empty()
        if self._root != other._root:
            return False
        if len(self._subtrees) != len(other._subtrees):
            return False

        for i in range(len(self._subtrees)):
            if self._subtrees[i] != other._subtrees[i]:
                return False

        return True

    def substitute(self, from_to: dict[str | int, str | int]) -> None:
        """
        Replace each value in this expression tree with its mapped value
        in the from_to dictionary.

        If a value is not in from_to, it remains unchanged.

        Note: from_to may contain variables, constants, or operators as keys or values.

        Preconditions:
        - The key-value pairs in from_to will result in a valid expression tree

        >>> exp_t = ExprTree('a', [])
        >>> exp_t.substitute({'a': 1})
        >>> print(exp_t)
        1
        >>> exp_t = ExprTree('*',[ExprTree('a', []), \
                                 ExprTree('*', [ExprTree('a', []),\
                                                ExprTree(1, [])])])
        >>> exp_t.substitute({'a': 2, '*': '+'})
        >>> print(exp_t)
        (2 + (2 + 1))
        """
        if self.is_empty():
            return None

        # Update root if it's in the mapping
        if self._root in from_to:
            self._root = from_to[self._root]

        # Recursively substitute in all subtrees
        for subtree in self._subtrees:
            subtree.substitute(from_to)

    def populate_lookup(self, lookup: dict[str, int]) -> None:
        """
        Add entries to lookup for all variables appearing in this expression tree.

        Each variable that was newly added to lookup maps to 0.
        Existing variables in lookup are not modified.

        >>> expr_t = ExprTree('a', [])
        >>> look_up = {}
        >>> expr_t.populate_lookup(look_up)
        >>> look_up['a']
        0
        >>> len(look_up)
        1
        >>> look_up['a'] = 3
        >>> expr_t.populate_lookup(look_up)
        >>> look_up['a']
        3
        >>> len(look_up)
        1
        """
        str_tree = str(self)
        for item in str_tree:
            if item in VARIABLES:
                if item not in lookup:
                    lookup[item] = 0

    def append(self, child: ExprTree) -> None:
        """
        Append child to this ExprTree's list of subtrees.

        Preconditions:
        - not self.is_empty()

        >>> exp_t = ExprTree('+', [ExprTree('a', []), ExprTree(3, [])])
        >>> print(exp_t)
        (a + 3)
        >>> exp_t.append(ExprTree(5, []))
        >>> print(exp_t)
        (a + 3 + 5)
        """
        self._subtrees.append(child)

    def copy(self) -> ExprTree:
        """
        Return a deep copy of this ExprTree.
        """
        if self.is_empty():
            return ExprTree(None, [])
        node = ExprTree(self._root, [])
        for c in self._subtrees:
            node._subtrees.append(c.copy())
        return node

    def visualize(self, g: nx.Graph, maps: tuple[dict[str, str],
                                                 dict[int, list[str]]],
                  path: str = '', depth: int = 0) -> None:
        """
        Helper for creating a visualization of this ExprTree using networkx
        and matplotlib.

        Preconditions:
        - For every node in the tree: if node._root in OPERATORS then
          len(node._subtrees) >= 2
        """
        label_map, at_depth = maps

        if depth not in at_depth:
            at_depth[depth] = []
        node_label = path + str(depth) + str(self._root)
        at_depth[depth].append(node_label)
        label_map[node_label] = str(self._root)
        g.add_node(node_label)
        i = 0
        for c in self._subtrees:
            c.visualize(g, (label_map, at_depth),
                        path + str(i), depth + 1)
            g.add_edge(node_label,
                       path + str(i) + str(depth + 1) + str(c._root))
            i += 1


@check_contracts
def construct_from_list(values: list[list[str | int]]) -> ExprTree:
    """
    Construct an expression tree from a nested list representation.

    Returns an empty tree if values is an empty list.

    Preconditions:
    - values encodes a valid expression tree
    - For every node in the tree specified by values: if the node represents
      an operator then it has at least 2 subtrees
    - all(len(elem) > 0 for elem in values)
    - not values or len(values[0]) == 1

    >>> example = []
    >>> exp_t = construct_from_list(example)
    >>> exp_t == ExprTree(None, [])
    True
    >>> example = [[5]]
    >>> exp_t = construct_from_list(example)
    >>> exp_t == ExprTree(5, [])
    True
    >>> print(exp_t)
    5
    >>> print(ExprTree(5, []))
    5
    >>> example = [['+'], [3, 'a']]
    >>> exp_t = construct_from_list(example)
    >>> subtrees = [ExprTree(3, []), ExprTree('a', [])]
    >>> exp_t == ExprTree('+', subtrees)
    True
    """
    if not values:
        return ExprTree(None, [])

    # Create root node
    root = ExprTree(values[0][0], [])

    if len(values) == 1:
        return root

    # Use a queue to track which nodes need their children processed
    node_queue = Queue()
    node_queue.enqueue((root, values[1]))

    sublist_index = 2

    while not node_queue.is_empty():
        current_node, children_values = node_queue.dequeue()

        for value in children_values:
            if value in OPERATORS and sublist_index < len(values):
                # Operator node - will get children from next sublist
                new_node = ExprTree(value, [])
                node_queue.enqueue((new_node, values[sublist_index]))
                sublist_index += 1
            else:
                # Leaf node (constant or variable)
                new_node = ExprTree(value, [])

            current_node.append(new_node)

    return root


def visualize(tree: ExprTree,
              display: bool = False,
              fname: str = "./expr_tree_sample") -> None:
    """
    Create a visualization of the given tree using networkx and matplotlib.

    If display is True, the image is shown. Otherwise, it's saved to fname.png.

    Preconditions:
    - For every node in the tree: if node._root in OPERATORS then
      len(node._subtrees) >= 2
    """
    g = nx.Graph()
    labels = {}
    at_depth = {}

    tree.visualize(g, (labels, at_depth))

    # Set position attribute for each tree node
    attrs = {}
    m = max([len(at_depth[d]) for d in at_depth])
    height = max(at_depth)
    for k in at_depth:
        nodes = at_depth[k]
        n = len(nodes)
        width = n / m
        for i in range(len(nodes)):
            if n == 1:
                loc = 0
            else:
                loc = -width + (2 * i * width / (n - 1))
            attrs[nodes[i]] = {'pos': (loc, -k / height)}

    nx.set_node_attributes(g, attrs)

    # Replace * with multiplication symbol
    for k in labels:
        labels[k] = labels[k].replace('*', u"\u00D7")

    _draw_graph(g, labels, fname, display)


def _draw_graph(g: nx.Graph,
                labels: dict[str, str],
                fname: str,
                display: bool) -> None:
    """
    Helper function for visualize.

    Use matplotlib to visualize g with the given labels.
    If display is False, save the image to fname. Otherwise, show the figure.
    """
    pos = nx.get_node_attributes(g, 'pos')
    plt.figure(figsize=(8, 6))
    options = {
        "font_size": 32,
        "node_size": 2800,
        "node_color": "white",
        "edgecolors": "black",
        "linewidths": 5,
        "width": 5,
    }
    nx.draw(g, pos,
            labels=labels,
            with_labels=True, font_weight='bold', **options)
    ax = plt.gca()
    ax.margins(0.10)
    plt.axis("off")
    if display:
        plt.show()
    else:
        plt.savefig(fname + ".png", dpi=300)
    plt.close()


if __name__ == "__main__":
    import doctest

    doctest.testmod()

    CHECK_PYTA = True
    if CHECK_PYTA:
        python_ta.check_all(config=pyta_config_et)
