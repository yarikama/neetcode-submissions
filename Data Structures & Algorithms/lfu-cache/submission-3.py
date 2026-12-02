from collections import defaultdict

class Node:

    def __init__(
        self, 
        key: int, 
        val: int,
        freq: int = 1,
        prev: "Node" | None = None,
        next: "Node" | None = None,
    ):
        self.key = key
        self.val = val
        self.freq = freq
        self.prev = prev
        self.next = next


class LinkedList:

    def __init__(self):
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left
        self.size = 0

    def __len__(self) -> int:
        return self.size

    def insert(self, node) -> None:
        prev, next = self.right.prev, self.right
        prev.next = node
        node.prev = prev
        node.next = next
        next.prev = node

        self.size += 1

    def remove(self, node) -> None:
        prev, next = node.prev, node.next
        prev.next = next
        node.prev = None
        node.next = None
        next.prev = prev

        self.size -= 1

    def pop_left(self) -> None | "Node":
        if len(self) == 0:
            return

        node = self.left.next
        self.remove(node)
        return node


class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.lru_freq = 0 # to pop which LL
        self.node_map = {} # key: node
        self.list_map = defaultdict(LinkedList) # freq: LL

    def counter(self, node):
        freq = node.freq
        self.list_map[freq].remove(node)

        if freq == self.lru_freq and len(self.list_map[freq]) == 0:
            self.lru_freq += 1

        node.freq += 1
        self.list_map[node.freq].insert(node)

    def get(self, key: int) -> int:
        if key not in self.node_map:
            return -1

        node = self.node_map[key]
        self.counter(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return

        if key in self.node_map:
            node = self.node_map[key]
            node.val = value
            self.counter(node)
            return

        if len(self.node_map) == self.cap:
            node = self.list_map[self.lru_freq].pop_left()
            del self.node_map[node.key]

        node = Node(key, value)
        self.node_map[key] = node
        self.list_map[1].insert(node)
        self.lru_freq = 1

# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)