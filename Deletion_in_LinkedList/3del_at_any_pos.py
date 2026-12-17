class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def del_at_any_pos(head,pos):
    if head is None or pos<1:
        return head
    if pos==1:
        return head.next
    temp=head
    for i in range(pos-2):
        if temp is None:
            return head
        temp=temp.next
    if temp is None or temp.next is None:
        return head
    temp.next=temp.next.next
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
head=del_at_any_pos(head,3)
display(head)