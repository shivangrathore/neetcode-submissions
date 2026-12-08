class CacheNode:
    def __init__(self, key: int, val: int, prev: 'Optional[CacheNode]' = None, next: 'Optional[CacheNode]' = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = None
        self.tail = None
        self.map = {}
        

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1

        node = self.map[key]
        
        if self.tail == node:
            return node.val

        if node == self.head:
            self.head = node.next

            if self.head:
                self.head.prev = None

        if node.prev:
            node.prev.next = node.next
        if node.next:
            node.next.prev = node.prev


        if self.tail:
            self.tail.next = node
            
        node.prev = self.tail
        node.next = None

        self.tail = node

        if not self.head:
            self.head = node

        return node.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]
            node.val = value
            self.get(key)
            return

        # Remove least recently used if necessary
        if len(self.map) == self.capacity:
            self.map.pop(self.head.key)
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            else:
                self.tail = None

        node = CacheNode(key, value, self.tail)
        if self.tail:
            self.tail.next = node

        self.tail = node

        if not self.head:
            self.head = node

        self.map[key] = node