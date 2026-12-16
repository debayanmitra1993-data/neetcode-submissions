class LLNode:
    def __init__(self, val, key, prev = None, next = None):
        self.val = val
        self.key = key
        self.prev = prev
        self.next = next     

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hmap = {}
        self.front = None
        self.rear = None
        self.currcap = 0
    
    def remove(self, node):
        if node.prev is None and node.next is None:
            self.front = None
            self.rear = None
        elif node.prev is not None and node.next is not None:
            prevnode = node.prev
            nextnode = node.next
            prevnode.next = nextnode
            nextnode.prev = prevnode
            node.prev = None
            node.next = None
        elif node.prev is not None and node.next is None:
            prevnode = node.prev
            self.rear = prevnode
            prevnode.next = None
            node.prev = None
        elif node.prev is None and node.next is not None:
            nextnode = node.next
            self.front = nextnode
            nextnode.prev = None
            node.next = None

    def get(self, key: int) -> int:
        if key not in self.hmap:
            return -1
    
        node = self.hmap[key]
        self.remove(node)
        self.insertatfront(node)
        return node.val
    
    def insertatfront(self, node):
        if self.front is None:
            self.front = node
            self.rear = node
        else:
            self.front.prev = node
            node.next = self.front
            self.front = node

    def put(self, key: int, value: int) -> None:
        if key not in self.hmap:
            node = LLNode(value, key)
            self.hmap[key] = node
            self.insertatfront(node)
            self.currcap += 1
        elif key in self.hmap:
            node = self.hmap[key]
            self.remove(node)
            self.insertatfront(node)
            node.val = value
        
        if self.currcap > self.capacity:
            node = self.rear
            self.remove(node)
            del self.hmap[node.key]
            self.currcap -= 1
