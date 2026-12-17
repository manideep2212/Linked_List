class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def del_beg(head):
    if head is None:
        return None
    head=head.next    #We have moved the head reference to the second node. The first node is no longer part of the list.
    return head
def display(head):
    while head:
        print(head.data,end=" -> ")
        head=head.next
    print("None")
head=Node(10)
head.next=Node(20)
head.next.next=Node(30)
head.next.next.next=Node(40)
head=del_beg(head)
display(head)
