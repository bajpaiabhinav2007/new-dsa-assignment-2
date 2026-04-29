# Experiment 11: Doubly Linked List

## Aim

# To implement *Doubly Linked List* where each node contains *previous and next pointers*.

# ## Program

# python
class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None

class DLL:
    def __init__(self):
        self.head=None

    def insert(self,data):
        new=Node(data)
        if self.head!=None:
            self.head.prev=new
            new.next=self.head
        self.head=new

    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end=" <-> ")
            temp=temp.next

d=DLL()
d.insert(10)
d.insert(20)
d.insert(30)

d.display()

# # . DLL advantage over SLL?
# Doubly Linked List (DLL) allows traversal in both directions (forward & backward).
# Insertion/deletion is easier because we have access to both prev and next.
# No need to traverse from head to find previous node.

# 2. Browser history mapping?
# Browser history works like a DLL.
# Each page has:
# prev → previous page
# next → next page
# Back button = move to prev
# Forward button = move to next.

# 3. Deletion ease in DLL?
# Deletion is faster and easier because we already have pointer to previous node.
# No need to traverse list to find previous node (unlike SLL).
