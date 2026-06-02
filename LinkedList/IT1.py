class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class LL:
    def __init__(self,value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def append(self,value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.length += 1


    def middle(self):
        slow = self.head
        fast = self.head

        while True:
            if fast is None:
                return False
            
            else:
                if fast.next is None:
                    break
                fast = fast.next.next
                slow = slow.next
            

        return True           
    
myll = LL(1)
myll.append(2)
myll.append(3)
myll.append(4)
myll.append(5)







print(myll.middle().value)




        