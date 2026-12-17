"""this is only logic not full code"""

def insert_at_beginning(head,data):
    new_node=Node(10)

    new_node.next=head  #The new node points to the current first node.
    head=new_node       #Now the head points to the new node.
    return head         #Important: We return head because the first node has changed. 

  #time complexity : O(1)