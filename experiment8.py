# Experiment 8: Arrays 2D (Matrix Operations)

## Aim

# To implement *2D arrays (matrices)* and perform basic operations such as *addition and traversal*.

## Program

# python
A = [[1,2],[3,4]]
B = [[5,6],[7,8]]

result = [[0,0],[0,0]]

for i in range(2):
    for j in range(2):
        result[i][j] = A[i][j] + B[i][j]

print("Matrix Addition Result:")
for row in result:
    print(row)


# # 1. Complexity of scanning a matrix?
# Scanning a matrix of size m × n takes O(m × n) time because we need to visit every element once.

# 2. Real-world use of 2D arrays?
# Images (pixels arranged in rows and columns)
# Game boards (like chess, tic-tac-toe)
# Spreadsheet data (rows × columns)
# Matrices in scientific calculations.

# 3. Memory layout idea (row-wise)?
# In row-wise (row-major order) storage, elements of each row are stored contiguously in memory.
# Example for 2×3 matrix: