"""
Problem: 0146. LRU Cache
Link: https://leetcode.com/problems/lru-cache/
Difficulty: Medium | Pattern: Hash Table, Linked List, Design

Intuition:
First approach is not O(1). Second one uses a doubly linked list to maintain the order of usage and a hash map for O(1) access.
"""

# first approach
class LRUCache:

    def __init__(self, capacity: int):
        if capacity > 0:
            self.capacity = capacity
        # create dictionary of range of numeric keys all filled with "-1"
        self.cache = dict()
        self.queue = []

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        else:
            self.queue.remove(key)
            self.queue.append(key)
            return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key not in self.cache and len(self.cache) < self.capacity:
            self.cache[key] = value
            self.queue.append(key)
        elif key not in self.cache and len(self.cache) == self.capacity:
            self.cache[key] = value
            self.cache.pop(self.queue[0])
            self.queue.pop(0)
            self.queue.append(key)
        else:
            self.cache[key] = value
            self.queue.remove(key)
            self.queue.append(key)
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)

# second one
class Node:
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # key -> Node
        
        # Sentinel head (least recently used) and tail (most recently used)
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_tail(self, node: Node) -> None:
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._add_to_tail(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self._remove(node)
            self._add_to_tail(node)
        else:
            if len(self.cache) == self.capacity:
                lru = self.head.next
                self._remove(lru)
                del self.cache[lru.key]
            
            new_node = Node(key, value)
            self.cache[key] = new_node
            self._add_to_tail(new_node)

