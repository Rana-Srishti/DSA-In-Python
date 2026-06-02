class Node:
    def __init__(self,value):
        self.value = value
        self.right = None
        self.left = None

class BST:
    def __init__(self):
        self.root = None
    
    def insert(self,value):
        new_node = Node(value)
        if self.root == None:
            self.root = new_node
        temp = self.root
        while True:
            if new_node.value == temp.value:
                 return False
            if new_node.value < self.root.value:
                if temp.left == None:
                    temp.left = new_node
                    return True
                else:
                    temp = temp.left

            else:
                if temp.right == None:
                    temp.right = new_node
                    return True
                else:
                    temp = temp.right
    
    def contains(self,value):
        temp = self.root
        while temp is not None:
            if value < temp.value:
                temp = temp.left
            elif value > temp.value:
                temp = temp.right
            else:
                return True
        return False
    
    def BFS(self):
        current_node = self.root
        queue = []
        results = []
        queue.append(current_node)
        while len(queue) > 0:
            current_node = queue.pop(0)
            results.append(current_node.value)
            if current_node.left is not None:
                queue.append(current_node.left)
            if current_node.right is not None:
                queue.append(current_node.right)
        return results
    
    def DFSPO(self):
        results = []
        def traverse(current_node  )


    
tree = BST()

tree.insert(47)
tree.insert(21)
tree.insert(76)
tree.insert(18)
tree.insert(27)
tree.insert(52)
tree.insert(82)

print(tree.BFS())



