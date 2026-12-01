class Node:

    def __init__(self, key, val, prv = None, nxt = None):
        self.key = key
        self.val = val
        self.prv = prv
        self.nxt = nxt

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.nxt = self.right
        self.right.prv = self.left

    def _remove(self, node):
        prv, nxt = node.prv, node.nxt
        prv.nxt, nxt.prv = nxt, prv

    def _insert(self, node):
        prv, nxt = self.right.prv, self.right
        prv.nxt, nxt.prv = node, node
        node.prv, node.nxt = prv, nxt

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        self._remove(self.cache[key])
        self._insert(self.cache[key])
        return self.cache[key].val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self._remove(self.cache[key])

        node = Node(key, value)
        self._insert(node)
        self.cache[key] = node

        if len(self.cache) > self.cap:
            lru = self.left.nxt
            self._remove(lru)
            del self.cache[lru.key]
