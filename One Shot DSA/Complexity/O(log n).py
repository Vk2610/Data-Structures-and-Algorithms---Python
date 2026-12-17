def find_name(name, target):
  left = 0
  right = len(name) - 1
  
  while left <= right:
    mid = left + (right - left) // 2
    
    if name[mid] == target:
      return mid
    elif name[mid] < target:
      left = mid + 1
    else:
      right = mid - 1
      
  return -1

# Example usage:
names = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Hannah", "Ivy", "Jack"]
target_name = "Eve"
result = find_name(names, target_name)

if result != -1:
  print(f"{target_name} found at index {result}.")
else:
  print(f"{target_name} not found in the list.")