# Homework Assignment 07 - Binary Search Trees and AVL Trees

![Coverage](coverage.svg)

This homework assignment implements AVL tree data structures with utility functions for finding maximum, minimum, and sum of values, as well as a hierarchical comment system.

## Requirements

- Python 3.8 or higher
- pytest >= 7.4.0
- pytest-cov >= 4.1.0
- coverage-badge >= 1.1.0

## Installation

1. Clone the repository
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Project Structure

```
src/
  utils/
    tree.py          # AVL tree implementation with utility functions
    comments.py      # Hierarchical comment system
tests/
  test_tree.py       # Tests for tree module
  test_comments.py   # Tests for comments module
```

## Tasks

### Task 1: Find Maximum Value in Tree

Implements a function to find the maximum value in a binary search tree or AVL tree.

**Usage Example:**

```python
from src.utils.tree import AVLTree, find_max

tree = AVLTree()
values = [10, 20, 5, 15, 30, 25]
for value in values:
    tree.add(value)

max_value = find_max(tree.root)
print(f"Maximum value: {max_value}")  # Output: Maximum value: 30
```

**Method:** `find_max(node)`
- **Parameters:** `node` - root node of the tree
- **Returns:** Maximum value in the tree, or None if tree is empty
- **Implementation:** Traverses to the rightmost node in the tree

### Task 2: Find Minimum Value in Tree

Implements a function to find the minimum value in a binary search tree or AVL tree.

**Usage Example:**

```python
from src.utils.tree import AVLTree, find_min

tree = AVLTree()
values = [10, 20, 5, 15, 30, 25]
for value in values:
    tree.add(value)

min_value = find_min(tree.root)
print(f"Minimum value: {min_value}")  # Output: Minimum value: 5
```

**Method:** `find_min(node)`
- **Parameters:** `node` - root node of the tree
- **Returns:** Minimum value in the tree, or None if tree is empty
- **Implementation:** Traverses to the leftmost node in the tree

### Task 3: Find Sum of All Values in Tree

Implements a function to find the sum of all values in a binary search tree or AVL tree.

**Usage Example:**

```python
from src.utils.tree import AVLTree, find_sum

tree = AVLTree()
values = [10, 20, 5, 15, 30, 25]
for value in values:
    tree.add(value)

total_sum = find_sum(tree.root)
print(f"Sum of all values: {total_sum}")  # Output: Sum of all values: 105
```

**Method:** `find_sum(node)`
- **Parameters:** `node` - root node of the tree
- **Returns:** Sum of all values in the tree, or 0 if tree is empty
- **Implementation:** Recursively traverses the tree and sums all node values

### Task 4: Hierarchical Comment System

Implements a hierarchical comment system where comments can have replies, which can also have replies, forming a tree structure.

**Usage Example:**

```python
from src.utils.comments import Comment

root_comment = Comment("Яка чудова книга!", "Бодя")
reply1 = Comment("Книга повне розчарування :(", "Андрій")
reply2 = Comment("Що в ній чудового?", "Марина")

root_comment.add_reply(reply1)
root_comment.add_reply(reply2)

reply1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
reply1.add_reply(reply1_1)

reply1.remove_reply()

root_comment.display()
```

**Output:**
```
Бодя: Яка чудова книга!
    Андрій: Цей коментар було видалено.
        Сергій: Не книжка, а перевели купу паперу ні нащо...
    Марина: Що в ній чудового?
```

**Class:** `Comment(text, author)`
- **Methods:**
  - `add_reply(reply)` - Adds a reply to the comment
  - `remove_reply()` - Soft deletes the comment (sets text to deletion message)
  - `display(indent=0)` - Recursively displays the comment tree with proper indentation

## AVL Tree Implementation

The AVL tree is a self-balancing binary search tree where the heights of the two child subtrees of any node differ by at most one.

**Class:** `AVLTree()`
- **Methods:**
  - `add(key)` - Inserts a value into the tree and maintains balance
  - `get_height(node)` - Returns the height of a node
  - `get_balance(node)` - Returns the balance factor of a node
  - `rotate_left(node)` - Performs left rotation
  - `rotate_right(node)` - Performs right rotation

**Class:** `Node(key)`
- **Attributes:**
  - `key` - The value stored in the node
  - `left` - Left child node
  - `right` - Right child node
  - `height` - Height of the node

## Running Tests

```bash
pytest tests/
```

## Code Coverage

Current code coverage: **100%**

To generate a coverage report:

```bash
pytest --cov=src --cov-report=html
```

View the detailed report by opening `htmlcov/index.html` in your browser.

## License

This is a homework assignment for educational purposes.
