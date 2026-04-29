# Experiment 10: Singly Linked List (Core Operations)

## Aim

# To implement *Singly Linked List* and perform *insert, delete, and traversal operations*.

## Program

# python
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class SLL:
    def __init__(self):
        self.head = None

    def insert(self,data):
        new = Node(data)
        new.next = self.head
        self.head = new

    def display(self):
        temp = self.head
        while temp:
            print(temp.data,end=" -> ")
            temp = temp.next

s = SLL()
s.insert(10)
s.insert(20)
s.insert(30)

s.display()

# # Why no shifting is needed in linked list?
# Because elements are not stored contiguously. Nodes are connected by pointers, so insertion/deletion only updates links.
# 2. Time complexity of insertion at beginning?
# O(1), because only one pointer change is needed.
# 3. Why traversal is O(n)?
# Because nodes are accessed sequentially from the head, so you must visit each node one by one.

