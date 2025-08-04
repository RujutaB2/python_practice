# Creating a tuple
my_tuple = ("apple", "banana", "cherry", 42)
print("Tuple:", my_tuple)

# Accessing elements
print("First Element:", my_tuple[0])
print("Last Element:", my_tuple[-1])

# Slicing
print("Slice:", my_tuple[1:3])

# Tuple is immutable, but we can convert to list to modify
temp_list = list(my_tuple)
temp_list.append("orange")
my_tuple = tuple(temp_list)
print("Modified Tuple:", my_tuple)
