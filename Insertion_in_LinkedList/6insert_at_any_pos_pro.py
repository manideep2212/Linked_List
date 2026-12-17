class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def insert_at_pos(head,data,pos):
    new_node=Node(data)

    if pos==1:
        new_node.next=head
        return new_node
    temp=head
    for i in range(pos-2):
        if temp is None:
            return head
        temp=temp.next
    if temp is None:
        return head

    new_node.next=temp.next
    temp.next=new_node
    return head
def display(head):
    while head:
        print(head.data, end=" -> ")
        head=head.next
    print("None")
head=Node(10)
head.next=Node(20)
head.next.next=Node(30)
head.next.next.next=Node(40)
head= insert_at_pos(head,99,6)
display(head)