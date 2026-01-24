import numpy as np

# Define matrix A and vector b
A = np.array([[4, 3, 0],
              [3, 4, -1],
              [0, -1, 4]], dtype=float)

b = np.array([24, 30, -24], dtype=float)

# Initialize L and U matrices
L = np.zeros_like(A)
U = np.zeros_like(A)

# LU Decomposition
n = A.shape[0]

for i in range(n):
    # Compute U's ith row
    for j in range(i, n):
        # Fill in the expression
        U[i, j] = A[i,j] - sum(L[i,p], U[p,j] for p in range(i))

    # Compute L's ith column
    for j in range(i, n):
        if i == j:
            # Diagonal of L is 1
            L[i, i] = 1 
            # Fill in the expression
        else:
            L[j, i] = A[i,j] - sum(L[i,k] * U) / U[i,j]

# Forward substitution to solve Ly = b
y = np.zeros_like(b)
for i in range(n):
    # Fill in the expression
    y[i] = b[i] - sum(L[i,k]*y[k] for k = 0...i-1) 

# Backward substitution to solve Ux = y
x = np.zeros_like(b)
for i in reversed(range(n)):
    # Fill in the expression
    x[i] = (y[i] - sum(U[i,k]*x[k] for k = i+1...n-1) / U[i,i]  

print("Solution from LU Decomposition:", x)

# Verify with NumPy built-in solver
x_np = np.linalg.solve(A, b)
print("Solution from np.linalg.solve:", x_np)