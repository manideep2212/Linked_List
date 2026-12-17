"""this is only logic not full code"""
def insert_at_end(head,data):
    new_node=Node(data)

    if head is None:
        return new_node

    temp=head
    while temp.next is not None:
        temp=temp.next
    temp.next=new_node
    return head


"""
Let's understand:
1. Create a new node.
2. If the linked list is empty, make the new node the head.
3. Otherwise, start from the head.
4. Traverse until the last node.
5. Connect the last node to the new node.

Why do we use: while temp.next is not None : Because we need to stop at the last node, not after it.

At the last node, temp.next is None.

Time complexity: O(n)
"""