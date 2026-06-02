class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self,value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def print_ll(self):
        temp = self.head
        while temp is not None:
             print(temp.value)
             temp = temp.next


    def append(self,value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True
    
    def prepend(self,value):
        new_value = Node(value)
        if self.length == 0:
            self.head = new_value
            self.tail = new_value
        else:
            temp = self.head
            self.head = new_value
            self.head.next = temp
        self.length += 1
        return True
        
    
    def popf(self):
        if self.length == 0:
            return None
        else:
            temp = self.head
            self.head = self.head.next
            temp.next = None
            self.length -= 1
            return temp
    

ll = LinkedList(1)
ll.append(2)
ll.append(3)

ll.print_ll()

print("--------------------------")

ll.prepend(0)
ll.print_ll()

print("--------------------------")
temp = ll.head.next
print(temp.next.next.value)




    

