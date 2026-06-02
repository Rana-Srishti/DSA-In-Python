class Node:
    def __init__(self,value):
        self.value = value
        self.next = None
        self.prev = None


class ddl:
    def __init__(self):
        self.value = None
        self.length = 0

    def print_dll(self):
        temp = self.head
        while temp.next is not None:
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
            self.tail.prev = self.head
        self.length += 1
        return True
    

dll = ddl()
dll.append(1)
dll.print_dll()