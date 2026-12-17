"""this is only logic , not full code"""

def insert_at_pos(head,data,pos):
    new_node=Node(data)

    if pos==1:
        new_node.next=head #Now the new node points to the old head
        return new_node    #Why return new_node? Because the new node has become the first node.
                           #Therefore, it is the new head.
    temp=head
    for i in range(pos-2): #Because we need to reach the node immediately before the position where we want to insert.
        if temp is None:   #This checks whether temp is None. 
                           #If it is None, we cannot continue traversing because there is no node to access.
         return head
        temp=temp.next     #This moves temp to the next node.
    if temp is None:
        return head
    new_node.next=temp.next
    temp.next=new_node
    return head

    """ Why do we need another check outside the loop?
    Because the loop might finish with temp becoming None.
    For example, if the linked list contains only:
    10 -> 20 -> 30 -> None
    And we try to insert at position 5.
    During traversal, temp can become None on the final iteration.
    The loop ends immediately, so the condition inside the loop doesn't get another chance to execute.
    This second condition catches that situation.
    If temp is None, we return the original head without inserting anything """