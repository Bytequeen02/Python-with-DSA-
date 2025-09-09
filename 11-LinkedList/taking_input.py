class Node:
    def __init__(self,value):
        self.data = value
        self.next = None


def print_ll(head):
    temp = head
    while (temp != None):
        print(temp.data)
        print(temp.data,end = "->")
        head = temp.next

    print()
    return

# return a head to a newly created  LL
def take_input():
    value = int(input("Enter the value of node : "))
    head = None
    tail = None

    while (value != -1):
        newNode = Node(value)
        if(head == None):
            head = newNode
        else:
            temp = head
            while(temp.next != None):
                temp = temp.next
            temp.next = newNode

        value = int(input("Enter the value of Node : "))

    return head

newNode = take_input()
print_ll(newNode)