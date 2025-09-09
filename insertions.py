from common import take_input_better,print_LL,Node

head = take_input_better()

print_LL(head)

def insert_at_head(head,data):
    newNode = Node(data)
    newNode.next = head
    head = newNode
    return head

n = int(input("Enter the data to be added at start: "))
head = insert_at_head(head,n)
print("After inerting at head")
print_LL(head)

def insert_at_tail(head,data):
    newNode = Node(data)
    temp = head
    while(temp.next != None):
        temp = temp.next
    temp.next = newNode
    newNode.next = None
    return head

n = int(input("Enter the data to be added at last: "))
head = insert_at_tail(head,n)
print("After inerting at end")
print_LL(head)

def insert_at_index(head,data,index):
    newNode = Node(data)
    temp = head
    i = 0
    while(i != index-1):
        temp = temp.next
        i += 1
    newNode.next = temp.next
    temp.next =newNode
    return head

n = int(input("Enter the data  tobe added: "))
place = int(input("Enter the index tobe added: "))
head = insert_at_index(head,n,place)
print("After inerting at index")
print_LL(head)
