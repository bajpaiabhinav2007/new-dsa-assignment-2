# # Experiment 13: Queue using Singly Linked List

# ## Aim

# To implement a *Queue using Linked List* supporting *enqueue and dequeue operations in O(1)*.

# ## Program

# python
class Queue:
    def __init__(self):
        self.queue=[]

    def enqueue(self,x):
        self.queue.append(x)

    def dequeue(self):
        if not self.queue:
            print("Underflow")
        else:
            return self.queue.pop(0)

    def display(self):
        print(self.queue)

q=Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()

q.dequeue()

q.display()

# bfs uses queue ?

# ans. BFS visits nodes level by level, so the first node discovered must be processed first. A queue (FIFO – First In First Out) helps maintain this order.

# FIFO Meaning ?

# ans . first in first out.

# Scheduling Example ?

# ans. Scheduling is the method used by the CPU to decide which process will execute first.
