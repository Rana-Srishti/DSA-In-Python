class Node:
    def __init__(self,value):
        self.value = value
        self.next = None


class ll:
    def __init__(self,value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def append (self,value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        self.tail.next = new_node
        self.tail = new_node
        self.length += 1
 
def findk(self,value):
        slow = self.head
        fast = self.head

        for i in range(value):
            fast = fast.next
            if fast is None:
                return None
        while fast is not None:
            fast = fast.next
            slow = slow.next
        return slow.value
        

my_linked_list = ll(1)
my_linked_list.append(2)
my_linked_list.append(3)
my_linked_list.append(4)
my_linked_list.append(5)


print(findk(my_linked_list,2))