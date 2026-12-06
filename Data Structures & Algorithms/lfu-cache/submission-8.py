from collections import defaultdict

class Node:

    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = self.next = None
        self.freq = 1


class LL:
    def __init__(self):
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left

        self.size = 0

    def __len__(self):
        return self.size

    def insert(self, node):
        prev, next = self.right.prev, self.right
        prev.next = node
        node.prev = prev
        node.next = next
        next.prev = node

        self.size += 1

    def remove(self, node):
        if len(self) == 0:
            return

        prev, next = node.prev, node.next
        prev.next = next
        next.prev = prev
        node.prev = node.next = None

        self.size -= 1

    def remove_lru(self) -> Node | None:
        if len(self) == 0:
            return None

        lru = self.left.next
        self.remove(lru)
        return lru


class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.lfu_freq = 0  
        self.key_node = {}
        self.freq_ll = defaultdict(LL)      

    def counter(self, node):
        old_freq = node.freq
        self.freq_ll[old_freq].remove(node)

        if self.lfu_freq == old_freq and len(self.freq_ll[old_freq]) == 0:
            self.lfu_freq += 1

        node.freq += 1
        self.freq_ll[node.freq].insert(node)

    def get(self, key: int) -> int:
        if key not in self.key_node:
            return -1

        self.counter(self.key_node[key])
        return self.key_node[key].val

    def put(self, key: int, value: int) -> None:
        if key in self.key_node:
            node = self.key_node[key]
            node.val = value
            self.counter(node)
            return 

        if len(self.key_node) == self.cap:
            lfu = self.freq_ll[self.lfu_freq].remove_lru()
            if lfu:
                del self.key_node[lfu.key]

        node = Node(key, value)
        self.freq_ll[1].insert(node)
        self.key_node[key] = node
        self.lfu_freq = 1
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)