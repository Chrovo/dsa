from enum import Enum

class Color(Enum):
    RED = 0
    BLACK = 1

class Node:
    def __init__(
        self,
        data: int,
        color: Color = Color.RED,
        left: Node | None = None,
        right: Node | None = None,
        parent: Node | None = None
    ) -> None:

        self.data = data
        self.color = color
        self.left = left
        self.right = right
        self.parent = parent

class RedBlackTree:
    def __init__(self) -> None:
        self.root = None

    def _default_bst_insert(self, data: int) -> Node | None:
        curr = self.root

        while curr:
            if data < curr.data:
                if curr.left:
                    curr = curr.left
                else:
                    curr.left = Node(data, parent=curr)
                    curr = curr.left
                    break
            elif data > curr.data:
                if curr.right:
                    curr = curr.right
                else:
                    curr.right = Node(data, parent=curr)
                    curr = curr.right
                    break
            else:
                curr = None

        return curr

    def _get_uncle(self, node: Node) -> Node | None:
        if node and node.parent and node.parent.parent:
            if node.parent.data < node.parent.parent.data:
                return node.parent.parent.right
            else:
                return node.parent.parent.left
        return None

    def _left_rotate(self, node: Node) -> None:
        if node and node.right:
            right_child_left = node.right.left
            node.right.parent = node.parent
            node.right.left = node

            if node.parent and node.data < node.parent.data:
                node.parent.left = node.right
            elif node.parent:
                node.parent.right = node.right
            else:
                self.root = node.right

            node.parent = node.right
            node.right = right_child_left

            if right_child_left:
                right_child_left.parent = node

    def _right_rotate(self, node: Node) -> None:
        if node and node.left:
            left_child_right = node.left.right
            node.left.parent = node.parent
            node.left.right = node

            if node.parent and node.data < node.parent.data:
                node.parent.left = node.left
            elif node.parent:
                node.parent.right = node.left
            else:
                self.root = node.left

            node.parent = node.left
            node.left = left_child_right
            if left_child_right:
                left_child_right.parent = node

    def _is_triangle(self, node: Node) -> bool:
        if node and node.parent and node.parent.parent:
            if node.data < node.parent.data and node.parent.data > node.parent.parent.data:
                return True
            elif node.data > node.parent.data and node.parent.data < node.parent.parent.data:
                return True
        return False

    def _adjust(self, node: Node) -> None:
        uncle = self._get_uncle(node)
        
        if uncle:
            if uncle.color == Color.RED: # case 2
                node.parent.color = Color.BLACK
                uncle.color = Color.BLACK
                node.parent.parent.color = Color.RED
                self._adjust(node.parent.parent)
            else: # case 3 & 4
                if self._is_triangle(node): # case 3
                    if node.data < node.parent.data:
                        self._right_rotate(node.parent)
                    else:
                        self._left_rotate(node.parent)
                else: # case 4
                    node.parent.color = Color.BLACK if node.parent.color == Color.RED else Color.RED
                    node.parent.parent.color = Color.BLACK if node.parent.parent.color == Color.RED else Color.RED
                    if node.data < node.parent.data:
                        self._right_rotate(node.parent.parent)
                    else:
                        self._left_rotate(node.parent.parent)
        
        return False

    def insert(self, data: int) -> bool:
        if not self.root: # case 1
            self.root = Node(data, Color.BLACK)
            return True
        else:
            new_node = self._default_bst_insert(data)
            return self._adjust(new_node)
