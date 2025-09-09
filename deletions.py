from common import take_input_better,print_LL

head = take_input_better()

def delete_at_head(head):
    if (head == None):
        return None
    newHead = head.next
    return newHead

print_LL(head)

'''
head = delete_at_head(head)
print("After Deletion")
print_LL(head)'''

def delete_at_tail(head):
    p = head
    q = head.next
    while(q.next != None):
        p = p.next
        q= q.next
    p.next = None
    return head

'''
head = delete_at_tail(head)
print("After Deletion")
print_LL(head)'''

def delete_at_index(head,index):
    if(head==None):
        print("LL is Empty")
        return head

    if(index==0):
        return head.next 
    
    temp = head
    count =0

    while(temp is not None and count<index-1):
        temp=temp.next
        count+=1

    if(temp is None or temp.next is None):
        print("Out of Bounds")
        return head
    
    nodeToBeDeleted = temp.next
    nodeAfterDeletedNode = nodeToBeDeleted.next
    
    temp.next = nodeAfterDeletedNode    
    return head

index = int(input("Enter the indexed to be deleted:"))
head = delete_at_index(head,index)
print("After Deletion")
print_LL(head)