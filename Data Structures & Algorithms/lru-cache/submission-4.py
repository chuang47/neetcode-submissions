class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.nodes = {}                  # key -> Node
        self.head = Node()               # dummy: head.next is the least recent
        self.tail = Node()               # dummy: tail.prev is the most recent
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_recent(self, node):         # insert just before the dummy tail
        last = self.tail.prev
        last.next = node
        node.prev = last
        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        self._remove(node)
        self._add_recent(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            node = self.nodes[key]
            node.val = value
            self._remove(node)
            self._add_recent(node)
        else:
            if len(self.nodes) == self.cap:
                lru = self.head.next
                self._remove(lru)
                del self.nodes[lru.key]
            node = Node(key, value)
            self.nodes[key] = node
            self._add_recent(node)