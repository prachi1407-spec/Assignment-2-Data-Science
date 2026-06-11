# Question 9:
# Create a nested tuple and access an element from the inner tuple.

# Theory:
# A nested tuple contains another tuple inside it.
# Multiple indexes are used to access inner elements.

nested_tuple = (10, 20, (30, 40, 50), 60)

print("Nested Tuple:", nested_tuple)
print("Element from inner tuple:", nested_tuple[2][1])