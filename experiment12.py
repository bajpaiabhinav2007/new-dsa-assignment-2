# Experiment 12: Stack using Linked List + Parentheses Checker

## Aim

# To implement a *Stack using Singly Linked List* and use it to *check balanced parentheses*.

# ## Program

# python
stack = []

def check_parentheses(exp):
    for ch in exp:
        if ch == '(':
            stack.append(ch)
        elif ch == ')':
            if not stack:
                return "Unbalanced"
            stack.pop()

    if not stack:
        return "Balanced"
    else:
        return "Unbalanced"

expr = "(a+b)*(c+d)"
print(check_parentheses(expr))

# 1. Why use SLL for stack?
# Efficient O(1) push and pop at head
# No size limit like arrays (dynamic memory)

# 2. How parentheses checking works?
# Push opening brackets (, {, [ into stack
# When closing bracket comes:
# Check top of stack
# If matching → pop
# Else → invalid
# If stack empty at end → valid

# 3. Why stack is suitable for this problem?
# Stack follows LIFO (Last In First Out)
# Last opened bracket must be closed first → perfect match
