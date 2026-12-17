def find_duplicates(numbers):
  for i in range(len(numbers)):
    for j in range(len(numbers)):
      if i != j and numbers[i] == numbers[j]:
        return True
  return False

# Example usage:
numbers = [1, 2, 3, 4, 5, 6, 3, 7, 6, 7, 8, 9, 10]
if find_duplicates(numbers):
  print("Duplicates found in the list.")
else:
  print("No duplicates found in the list.")
  
# Time Complexity: O(n^2) - The function uses two nested loops to compare each element with every other element in the list, resulting in a quadratic time complexity.