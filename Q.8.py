# Question 8:
# Convert a tuple into a list and then convert the list back into a tuple.

# Theory:
# list() converts a tuple into a list.
# tuple() converts a list into a tuple.

my_tuple = (10, 20, 30, 40, 50)

my_list = list(my_tuple)
print("Tuple converted to List:", my_list)

new_tuple = tuple(my_list)
print("List converted back to Tuple:", new_tuple)