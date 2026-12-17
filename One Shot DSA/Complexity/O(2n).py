# Worst case 

# Time Complexity: O(2^n)

def fibonacci(n):
    # Base cases: O(1)
    if n <= 1:
        return n
    
    # Recursive step: makes 2 branching calls per level
    return fibonacci(n - 1) + fibonacci(n - 2)

# Example usage
print(fibonacci(5))  # Output: 5