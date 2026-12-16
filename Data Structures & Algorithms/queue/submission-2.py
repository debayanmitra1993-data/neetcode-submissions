class LLNode:
    def __init__(self, val, next= None, prev = None):
        self.val = val
        self.prev = prev
        self.next = next 
    
class Deque:
    def __init__(self):
        self.head = None
        self.tail = None
        self.lenll = 0

    def isEmpty(self) -> bool:
        if self.lenll == 0:
            return True
        else:
            return False

    def append(self, value: int) -> None:
        llnode = LLNode(value)
        if self.head is None and self.tail is None:
            self.head = llnode
            self.tail = llnode
        else:
            pointer = self.tail
            llnode.prev = pointer
            pointer.next = llnode
            self.tail = llnode
        self.lenll += 1

    def appendleft(self, value: int) -> None:
        llnode = LLNode(value)
        if self.head is None and self.tail is None:
            self.head = llnode
            self.tail = llnode
        else:
            pointer = self.head
            llnode.next = pointer
            pointer.prev = llnode
            self.head = llnode
        self.lenll += 1
        
    def pop(self) -> int:
        if self.isEmpty() == True:
            return -1
        if self.lenll == 1:
            llnode = self.tail
            self.head = None
            self.tail = None
            self.lenll -= 1
            return llnode.val
        
        retval = self.tail.val
        pointer = self.tail.prev
        self.tail.prev = None
        pointer.next = None
        self.lenll -= 1
        self.tail = pointer
        return retval
        

    def popleft(self) -> int:
        if self.isEmpty() == True:
            return -1
        if self.lenll == 1:
            llnode = self.tail
            self.head = None
            self.tail = None
            self.lenll -= 1
            return llnode.val
        
        retval = self.head.val
        pointer = self.head.next
        self.head.next = None
        pointer.prev = None
        self.lenll -= 1
        self.head = pointer
        return retval

        
