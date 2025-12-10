"""Tests for tree module."""

import pytest
from src.utils.tree import AVLTree, Node, find_max, find_min, find_sum


class TestNode:
    """Test cases for Node class."""

    def test_node_creation(self):
        """Test that a node is created with correct initial values."""
        node = Node(10)
        assert node.key == 10
        assert node.left is None
        assert node.right is None
        assert node.height == 1


class TestAVLTree:
    """Test cases for AVL Tree."""

    def test_empty_tree(self):
        """Test empty tree initialization."""
        tree = AVLTree()
        assert tree.root is None

    def test_single_insert(self):
        """Test inserting a single element."""
        tree = AVLTree()
        tree.add(10)
        assert tree.root.key == 10
        assert tree.root.left is None
        assert tree.root.right is None

    def test_multiple_inserts(self):
        """Test inserting multiple elements."""
        tree = AVLTree()
        values = [10, 20, 30, 40, 50, 25]
        for val in values:
            tree.add(val)
        assert tree.root is not None

    def test_avl_balance_left_left(self):
        """Test AVL tree balancing for left-left case."""
        tree = AVLTree()
        tree.add(30)
        tree.add(20)
        tree.add(10)
        assert tree.root.key == 20
        assert tree.root.left.key == 10
        assert tree.root.right.key == 30

    def test_avl_balance_right_right(self):
        """Test AVL tree balancing for right-right case."""
        tree = AVLTree()
        tree.add(10)
        tree.add(20)
        tree.add(30)
        assert tree.root.key == 20
        assert tree.root.left.key == 10
        assert tree.root.right.key == 30

    def test_avl_balance_left_right(self):
        """Test AVL tree balancing for left-right case."""
        tree = AVLTree()
        tree.add(30)
        tree.add(10)
        tree.add(20)
        assert tree.root.key == 20
        assert tree.root.left.key == 10
        assert tree.root.right.key == 30

    def test_avl_balance_right_left(self):
        """Test AVL tree balancing for right-left case."""
        tree = AVLTree()
        tree.add(10)
        tree.add(30)
        tree.add(20)
        assert tree.root.key == 20
        assert tree.root.left.key == 10
        assert tree.root.right.key == 30

    def test_duplicate_insert(self):
        """Test that duplicate values are not inserted."""
        tree = AVLTree()
        tree.add(10)
        tree.add(10)
        assert tree.root.key == 10
        assert tree.root.left is None
        assert tree.root.right is None

    def test_get_height(self):
        """Test get_height method."""
        tree = AVLTree()
        assert tree.get_height(None) == 0
        tree.add(10)
        assert tree.get_height(tree.root) == 1

    def test_get_balance(self):
        """Test get_balance method."""
        tree = AVLTree()
        assert tree.get_balance(None) == 0
        tree.add(10)
        assert tree.get_balance(tree.root) == 0


class TestFindMax:
    """Test cases for find_max function."""

    def test_find_max_empty_tree(self):
        """Test finding max in an empty tree."""
        assert find_max(None) is None

    def test_find_max_single_node(self):
        """Test finding max in a tree with one node."""
        tree = AVLTree()
        tree.add(10)
        assert find_max(tree.root) == 10

    def test_find_max_multiple_nodes(self):
        """Test finding max in a tree with multiple nodes."""
        tree = AVLTree()
        values = [10, 20, 5, 15, 30, 25]
        for val in values:
            tree.add(val)
        assert find_max(tree.root) == 30

    def test_find_max_left_skewed(self):
        """Test finding max in a left-skewed tree."""
        tree = AVLTree()
        values = [30, 20, 10]
        for val in values:
            tree.add(val)
        assert find_max(tree.root) == 30

    def test_find_max_right_skewed(self):
        """Test finding max in a right-skewed tree."""
        tree = AVLTree()
        values = [10, 20, 30]
        for val in values:
            tree.add(val)
        assert find_max(tree.root) == 30


class TestFindMin:
    """Test cases for find_min function."""

    def test_find_min_empty_tree(self):
        """Test finding min in an empty tree."""
        assert find_min(None) is None

    def test_find_min_single_node(self):
        """Test finding min in a tree with one node."""
        tree = AVLTree()
        tree.add(10)
        assert find_min(tree.root) == 10

    def test_find_min_multiple_nodes(self):
        """Test finding min in a tree with multiple nodes."""
        tree = AVLTree()
        values = [10, 20, 5, 15, 30, 25]
        for val in values:
            tree.add(val)
        assert find_min(tree.root) == 5

    def test_find_min_left_skewed(self):
        """Test finding min in a left-skewed tree."""
        tree = AVLTree()
        values = [30, 20, 10]
        for val in values:
            tree.add(val)
        assert find_min(tree.root) == 10

    def test_find_min_right_skewed(self):
        """Test finding min in a right-skewed tree."""
        tree = AVLTree()
        values = [10, 20, 30]
        for val in values:
            tree.add(val)
        assert find_min(tree.root) == 10


class TestFindSum:
    """Test cases for find_sum function."""

    def test_find_sum_empty_tree(self):
        """Test finding sum in an empty tree."""
        assert find_sum(None) == 0

    def test_find_sum_single_node(self):
        """Test finding sum in a tree with one node."""
        tree = AVLTree()
        tree.add(10)
        assert find_sum(tree.root) == 10

    def test_find_sum_multiple_nodes(self):
        """Test finding sum in a tree with multiple nodes."""
        tree = AVLTree()
        values = [10, 20, 5, 15, 30, 25]
        for val in values:
            tree.add(val)
        assert find_sum(tree.root) == sum(values)

    def test_find_sum_balanced_tree(self):
        """Test finding sum in a balanced tree."""
        tree = AVLTree()
        values = [50, 25, 75, 10, 30, 60, 80]
        for val in values:
            tree.add(val)
        assert find_sum(tree.root) == sum(values)

    def test_find_sum_negative_values(self):
        """Test finding sum with negative values."""
        tree = AVLTree()
        values = [-10, -20, 5, 15, -30, 25]
        for val in values:
            tree.add(val)
        assert find_sum(tree.root) == sum(values)

    def test_find_sum_zero_value(self):
        """Test finding sum with zero value."""
        tree = AVLTree()
        values = [0, 10, -10, 5]
        for val in values:
            tree.add(val)
        assert find_sum(tree.root) == sum(values)
