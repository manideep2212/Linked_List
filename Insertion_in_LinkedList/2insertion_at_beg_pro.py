class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

def insert_at_beg(head,data):
    new_node=Node(data)
    new_node.next=head
    head=new_node
    return head

def display(head):
    while head:
        print(head.data,end=" -> ")
        head=head.next
    print("None")
head=Node(10)
head.next=Node(20)
head.next.next=Node(30)
head=insert_at_beg(head,5)
display(head)