from typing import Optional

DEGREE = 3
MIN_KEYS = DEGREE - 1 
MAX_KEYS = DEGREE * 2 - 1

Key = int
Value = str

class Node:
    def __init__(self, keys: list[Key], parent: Optional['InnerNode']):
        self.keys: list[Key] = keys
        self.parent: InnerNode | None = parent

    key_count: int = property(lambda self: len(self.keys))
    is_full: bool = property(lambda self: self.key_count == MAX_KEYS)
    
    def get_key_index(self, key: Key) -> int:
        # TODO remake to binary search
        for i in range(self.key_count):
            if key < self.keys[i]:
                return i
        return self.key_count
    
    def insert_key(self, key: Key) -> int:
        self.keys.append(key)
        for i in range(self.key_count - 1, 0, -1):
            if self.keys[i - 1] < key:
                return i
            self.keys[i - 1], self.keys[i] = self.keys[i], self.keys[i - 1]
        return 0


class InnerNode(Node):
    def __init__(self, keys: list[Key], children: list[Node],
                 parent: Optional['InnerNode']):
        super().__init__(keys, parent)
        self.children = children

    def insert(self, key: Key, value: Value) -> bool:
        index = self.get_key_index(key)
        child = self.children[index]
        if child.is_full:
            self.split(child)
            if key >= self.keys[index]:
                child = self.children[index + 1]
        child.insert(key, value)

    def split(self, child: Node):
        assert child.is_full
        
        if isinstance(child, InnerNode):
            sibling = InnerNode(child.keys[DEGREE:], 
                                child.children[DEGREE:], child.parent)
            to_promote = child.keys[DEGREE - 1]
            for _ in range(DEGREE):
                child.children.pop()
                child.keys.pop()
        else:
            sibling = Leaf(child.keys[DEGREE:], child.values[DEGREE:], 
                           child.parent, child.right_sibling)
            child.right_sibling = sibling
            to_promote = child.keys[DEGREE]

            for _ in range(DEGREE - 1):
                child.values.pop()
                child.keys.pop()

        index = self.insert_key(to_promote)
        self.children.insert(index + 1, sibling)


class Leaf(Node):
    def __init__(self, keys: list[Key], values: list[Value], 
                 parent: InnerNode | None, sibling: Optional['Leaf']):
        super().__init__(keys, parent)
        self.values = values
        self.right_sibling = sibling

    def insert(self, key: Key, value: Value) -> bool:
        index = self.insert_key(key)
        self.values.insert(index, value)

    def search(self, key: Key) -> Value | None:
        index = self.get_key_index(key) - 1
        if index >= 0 and key == self.keys[index]:
            return self.values[index]
        return None


class Tree:
    def __init__(self):
        self.root = Leaf([], [], None, None)

    def _search_leaf(self, key: Key) -> Leaf:
        node = self.root
        while True:
            if isinstance(node, Leaf):
                return node
            node = node.children[node.get_key_index(key)]

    def search(self, key: Key) -> Value | None:
        return self._search_leaf(key).search(key)

    def insert(self, key: Key, value: Value) -> None:
        if self.root.is_full:
            new_root = InnerNode([], [self.root], None)
            self.root.parent = new_root
            new_root.split(self.root)
            self.root = new_root
        self.root.insert(key, value)