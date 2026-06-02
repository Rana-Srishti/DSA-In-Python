class Node:
    def __init__(self,value):
        self.value = value
        self.next = None
        self.prev = None
    
class DoublyLinkedList:
    def __init__(self,value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
    
    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next

    def append(self,value):
        new_node = Node(value)
        temp = self.tail
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
        self.length += 1
        return True

    def pop(self):
        if self.length == 0:
            return None
        temp = self.tail
        if self.length == 1:
            self.head = None
            self.tail = None  
        else:
            self.tail = self.tail.prev
            self.tail.next = None
            temp.prev = None
        self.length -= 1
        return temp 
    
    def prepend(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            temp = self.head
            self.head = new_node
            self.head.next = temp
            temp.prev = self.head
        self.length += 1
        return True
    
    def popf(self):
        if self.length == 0:
            return None
        if self.length == 1:
            temp = self.head
            self.head = None
            self.tail = None
            return temp
        else:
            temp = self.head
            self.head = self.head.next
            self.head.prev = None
            temp.next = None
        self.length -= 1
        return temp
        
    def get(self,index):
        if index < 0 or index > self.length-1:
           return None
        if index <= (self.length/2):
            temp = self.head
            for i in range(index):
                temp = temp.next
            return temp
        else:        
            temp = self.tail
            for i in range(self.length,index+1,-1):
                temp = temp.prev
            return temp
    
    def setval(self,index,value):
        temp = self.get(index)
        if temp:
            temp.value = value
            return True
        else:
            return False
    
    def insert(self,index,value):
        new_node = Node(value)
        if index < 0 or index >= self.length:
            return False
        if index == 0:
            self.prepend(new_node)
        if index == self.length:
            self.append(new_node)
        else:
            bef = self.get(index-1)
            aft = bef.next
            new_node.prev = bef
            new_node.next = aft
            bef.next = new_node
            aft.prev = new_node
            self.length += 1
            return True
        
    def remove(self,index):
        temp = self.get(index)
        if index < 0 or index > 0:
            return None
        if index == 0:
            self.popf()
        if index == self.length-1:
            self.pop()
        else:
           bef = self.get(index-1)
           aft = self.get(index+1)
           bef.next = aft
           aft.prev = bef
           temp.prev = None
           aft.prev = None
           self.length -= 1
           return True


ddl = DoublyLinkedList(1)
ddl.append(2)

ddl.prepend(0)

ddl.append(3)
ddl.print_list()

print("---------------------------")


ddl.print_list()
