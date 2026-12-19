# create node class
class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    # fixed size, 
    # optimal: get and put O(1)
    # track capcacity, hashmap of key to node, dobly linked list
    # left right ptrs are dummy nodes to least recently used and most ru

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # map key to node
        # dummy ptr nodes
        self.left = Node(0,0)
        self.right = Node(0,0)
        # connect them then insert between later
        self.left.next = self.right
        self.right.prev = self.left

    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        prev.next = node
        nxt.prev = node
        node.next, node.prev = nxt, prev
        
    def remove(self, node): 
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    def get(self, key: int) -> int:
        # -1 otherwise
        if key in self.cache:
            # remove then insert at right
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
        return -1

    def put(self, key: int, value: int) -> None:
        # if exists, update; otherwise insert;
        # if exceed capacity, evict least recently used key
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity: 
            # remove from the list and delete LRU from hashmap
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key] # delete from hashmap

