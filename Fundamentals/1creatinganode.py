#4. Creating a Node in Python
#First, understand how to create a node.
class Node:   
     def __init__(self, data):        
        self.data = data        
        self.next = None
n1 = Node(10)

print(n1.data)  # 10
print(n1.next)  # None



"""Let's understand each line:
#- class Node: Creates a Node class.
- self.data = data: Stores the node's value.
- self.next = None: Initially, the node doesn't point anywhere.
Let's create a node: """