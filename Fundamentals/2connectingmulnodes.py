"""Connecting Multiple Nodes
Now let's create three nodes and connect them."""

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
n1=Node(10)
n2=Node(20)
n3=Node(30)

n1.next=n2  #connects 10 to 20.
n2.next=n3  #connects 20 to 30
head=n1     #stores the reference to the frist node

"""Traversing a Linked List : Traversal means visiting every node one by one."""

temp=head                #starts at the first node.
while temp is not None:  #The loop stops when temp becomes None.
    print(temp.data)     #prints the current node's value.
    temp=temp.next       #moves to the next node.