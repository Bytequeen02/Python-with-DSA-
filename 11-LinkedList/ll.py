class Node:
    def __init__(self,value):
        self.data = value
        self.next = None


def print_ll(head):
    while (head != None):
        print(head.data)
        head = head.next

first = Node(10)
second = Node(20)
third = Node(30)

head = first
first.next = second
second.next = third

print_ll(second)
