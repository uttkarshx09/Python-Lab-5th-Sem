import numpy as np   # Import NumPy library for matrix operations
# Function to create a random matrix
def random_matrix(rows, cols):
    matrix = np.random.randint(1, 10, size=(rows, cols))  # numbers between 1 and 9
    return matrix
# Function to add two matrices
def add_matrices(a, b):
    return a + b
# Function to multiply two matrices
def multiply_matrices(a, b):
    return np.dot(a, b)   # or use a @ b
# Main part of the program
def main():
    # Create two 3x3 random matrices
    A = random_matrix(3, 3)
    B = random_matrix(3, 3)
    print("Matrix A:")
    print(A)
    print("\nMatrix B:")
    print(B)
    # Add matrices
    print("\nA + B (Addition):")
    print(add_matrices(A, B))
    # Multiply matrices
    print("\nA x B (Multiplication):")
    print(multiply_matrices(A, B))
# Run the program
if __name__ == "__main__":
    main()
