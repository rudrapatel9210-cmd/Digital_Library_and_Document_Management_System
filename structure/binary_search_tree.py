"""
Binary Search Tree (BST) Implementation for Digital Library System.
Used for efficient indexing, searching, ordered traversal, and deletion of books by Book ID.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""


class BSTNode:
    """
    Represents a node in the Binary Search Tree.
    Contains key (book_id), associated book data dict, and left/right child pointers.
    """

    def __init__(self, key, data=None):
        self.key = key
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    """
    Custom Binary Search Tree (BST) for fast hierarchical indexing of books.
    Maintains the BST invariant:
      Left Subtree Keys < Node Key < Right Subtree Keys
    """

    def __init__(self):
        """Initialize an empty Binary Search Tree."""
        self.root = None
        self._count = 0

    def is_empty(self):
        """Check if BST is empty."""
        return self.root is None

    def size(self):
        """Return the number of nodes stored in the tree."""
        return self._count

    def insert(self, key, data=None):
        """
        Insert a new (key, data) pair into the BST.
        Avoids duplicates: updates data if key exists.
        """
        if self.root is None:
            self.root = BSTNode(key, data)
            self._count += 1
            return True

        return self._insert_recursive(self.root, key, data)

    def _insert_recursive(self, current, key, data):
        if key < current.key:
            if current.left is None:
                current.left = BSTNode(key, data)
                self._count += 1
                return True
            else:
                return self._insert_recursive(current.left, key, data)
        elif key > current.key:
            if current.right is None:
                current.right = BSTNode(key, data)
                self._count += 1
                return True
            else:
                return self._insert_recursive(current.right, key, data)
        else:
            # Duplicate key: update data record
            current.data = data
            return False

    def search(self, key):
        """
        Search for a book by key (e.g. book_id) in the BST.
        Returns the data dictionary and comparison count, or (None, comparisons).
        """
        return self._search_recursive(self.root, key, 0)

    def _search_recursive(self, current, key, comparisons):
        if current is None:
            return None, comparisons

        comparisons += 1
        if key == current.key:
            return (current.data if current.data is not None else {"id": current.key}), comparisons
        elif key < current.key:
            return self._search_recursive(current.left, key, comparisons)
        else:
            return self._search_recursive(current.right, key, comparisons)

    def inorder(self):
        """
        Inorder traversal (Left, Root, Right).
        Returns a list of keys/records in sorted ascending order.
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, current, result):
        if current is not None:
            self._inorder_recursive(current.left, result)
            result.append(current.data if current.data is not None else current.key)
            self._inorder_recursive(current.right, result)

    def preorder(self):
        """
        Preorder traversal (Root, Left, Right).
        Useful for copying or serializing the tree structure.
        """
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, current, result):
        if current is not None:
            result.append(current.key)
            self._preorder_recursive(current.left, result)
            self._preorder_recursive(current.right, result)

    def postorder(self):
        """
        Postorder traversal (Left, Right, Root).
        Useful for bottom-up tree processing or memory cleanup.
        """
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, current, result):
        if current is not None:
            self._postorder_recursive(current.left, result)
            self._postorder_recursive(current.right, result)
            result.append(current.key)

    def delete(self, key):
        """
        Delete a node with matching key from the BST.
        Properly handles 3 cases:
          1. Node is a leaf (0 children)
          2. Node has 1 child
          3. Node has 2 children (replaced by in-order successor)
        """
        self.root, deleted = self._delete_recursive(self.root, key)
        if deleted:
            self._count -= 1
        return deleted

    def _delete_recursive(self, current, key):
        if current is None:
            return None, False

        deleted = False
        if key < current.key:
            current.left, deleted = self._delete_recursive(current.left, key)
        elif key > current.key:
            current.right, deleted = self._delete_recursive(current.right, key)
        else:
            # Found node to delete
            deleted = True

            # Case 1 & 2: 0 or 1 child
            if current.left is None:
                return current.right, True
            elif current.right is None:
                return current.left, True

            # Case 3: 2 children
            # Find inorder successor (smallest node in right subtree)
            successor = self._find_min_node(current.right)
            current.key = successor.key
            current.data = successor.data
            current.right, _ = self._delete_recursive(current.right, successor.key)

        return current, deleted

    def _find_min_node(self, current):
        """Find the node with the minimum key in a subtree."""
        while current.left is not None:
            current = current.left
        return current

    def get_ascii_tree(self):
        """
        Generate an ASCII string diagram representation of the BST.
        Uses standard ASCII characters (+--, |--, |) to ensure compatibility
        across all console encodings including Windows cp1252.
        """
        lines = []

        def _build_str(node, prefix="", is_left=True):
            if node is not None:
                if node.right is not None:
                    _build_str(node.right, prefix + ("|   " if is_left else "    "), False)
                lines.append(prefix + ("\\-- " if is_left else "+-- ") + str(node.key))
                if node.left is not None:
                    _build_str(node.left, prefix + ("    " if is_left else "|   "), True)

        if self.root is None:
            return "(Empty Tree)"
        _build_str(self.root, "", True)
        return "\n".join(lines)
