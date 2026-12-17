class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def del_end(head):
    if head is None:
        return None
    if head.next is None:
        return None
    temp=head
    while temp.next.next is not None: #The loop stops when temp.next.next becomes None.
        temp=temp.next
    temp.next=None                    #Remove the last node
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
head=del_end(head)
display(head)