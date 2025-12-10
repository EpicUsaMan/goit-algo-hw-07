"""Binary Search Tree and AVL Tree implementation with utility functions."""


class Node:
    """Node class for binary tree."""

    def __init__(self, key):
        """Initialize a tree node.

        Args:
            key: The value to store in the node
        """
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    """AVL Tree implementation with self-balancing properties."""

    def __init__(self):
        """Initialize an empty AVL tree."""
        self.root = None

    def get_height(self, node):
        """Get the height of a node.

        Args:
            node: The node to get the height of

        Returns:
            int: The height of the node, or 0 if node is None
        """
        if not node:
            return 0
        return node.height

    def get_balance(self, node):
        """Get the balance factor of a node.

        Args:
            node: The node to get the balance factor of

        Returns:
            int: The balance factor (left height - right height)
        """
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def rotate_left(self, z):
        """Perform a left rotation on the given node.

        Args:
            z: The node to rotate

        Returns:
            Node: The new root after rotation
        """
        y = z.right
        T2 = y.left

        y.left = z
        z.right = T2

        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y

    def rotate_right(self, z):
        """Perform a right rotation on the given node.

        Args:
            z: The node to rotate

        Returns:
            Node: The new root after rotation
        """
        y = z.left
        T3 = y.right

        y.right = z
        z.left = T3

        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y

    def insert(self, node, key):
        """Insert a key into the AVL tree.

        Args:
            node: The current node
            key: The value to insert

        Returns:
            Node: The root of the updated tree
        """
        if not node:
            return Node(key)

        if key < node.key:
            node.left = self.insert(node.left, key)
        elif key > node.key:
            node.right = self.insert(node.right, key)
        else:
            return node

        node.height = 1 + max(
            self.get_height(node.left), self.get_height(node.right)
        )

        balance = self.get_balance(node)

        if balance > 1 and key < node.left.key:
            return self.rotate_right(node)

        if balance < -1 and key > node.right.key:
            return self.rotate_left(node)

        if balance > 1 and key > node.left.key:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        if balance < -1 and key < node.right.key:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def add(self, key):
        """Add a key to the AVL tree.

        Args:
            key: The value to add
        """
        self.root = self.insert(self.root, key)


def find_max(node):
    """Find the maximum value in a binary search tree or AVL tree.

    Args:
        node: The root node of the tree

    Returns:
        The maximum value in the tree, or None if the tree is empty
    """
    if not node:
        return None

    current = node
    while current.right:
        current = current.right

    return current.key


def find_min(node):
    """Find the minimum value in a binary search tree or AVL tree.

    Args:
        node: The root node of the tree

    Returns:
        The minimum value in the tree, or None if the tree is empty
    """
    if not node:
        return None

    current = node
    while current.left:
        current = current.left

    return current.key


def find_sum(node):
    """Find the sum of all values in a binary search tree or AVL tree.

    Args:
        node: The root node of the tree

    Returns:
        int: The sum of all values in the tree, or 0 if the tree is empty
    """
    if not node:
        return 0

    return node.key + find_sum(node.left) + find_sum(node.right)
