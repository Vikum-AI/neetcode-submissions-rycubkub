class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.next = self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        self.left = Node(0, 0)
        self.right = Node(0, 0)

        self.left.next = self.right
        self.right.prev = self.left

    # insert to the right
    def insert(self, node):
        prev, next = self.right.prev, self.right 
        prev.next = next.prev = node
        node.prev, node.next = prev, self.right

    def remove(self, node):
        prev, next = node.prev, node.next
        prev.next, next.prev = next, prev

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val

        return -1


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            del self.cache[key]
        
        if len(self.cache) >= self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]

        node = Node(key, value)

        self.insert(node)
        self.cache[key] = node


