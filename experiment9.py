# Experiment 9: Dynamic Array Simulation

## Aim

# To simulate a *dynamic array* that resizes automatically and understand *amortized time complexity*.

# ## Program

# python
class DynamicArray:
    def __init__(self):
        self.data = []

    def append(self, value):
        self.data.append(value)

    def pop(self):
        if len(self.data) == 0:
            print("Underflow")
        else:
            return self.data.pop()

    def display(self):
        print(self.data)

arr = DynamicArray()

arr.append(10)
arr.append(20)
arr.append(30)

arr.display()

arr.pop()
arr.display()

# # 1. What is amortized complexity?
# Amortized complexity means the average time per operation over many operations. Even if some operations (like resizing) take more time, most are fast, so the average remains efficient (e.g., append ≈ O(1)).
# 2. Why doubling helps?
# Doubling the array size reduces the number of resizes. Instead of resizing frequently, capacity grows exponentially, so total resizing cost is spread out → making append efficient overall.
# 3. Why pop-end is O(1)?
# Because removing the last element does not require shifting any elements—just decrease the size by 1.

