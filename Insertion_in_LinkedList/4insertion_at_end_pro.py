class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def insert_at_end(head,data):
    new_node=Node(data)
    if head is None:
        return new_node
    temp=head
    while temp.next is not None:
        temp=temp.next
    temp.next=new_node
    return head
def display(head):
    while head:
        print(head.data,end=" -> ")
        head=head.next
    print("none")

head=Node(10)
head.next=Node(20)
head.next.next=Node(30)
head=insert_at_end(head,5)
display(head)