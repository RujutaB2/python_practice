# Creating a dictionary
my_dict = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}
print("Dictionary:", my_dict)

# Accessing values
print("Name:", my_dict["name"])

# Adding a new key-value pair
my_dict["email"] = "alice@example.com"
print("After Adding Email:", my_dict)

# Updating a value
my_dict["age"] = 26
print("After Updating Age:", my_dict)

# Removing a key-value pair
del my_dict["city"]
print("After Deleting City:", my_dict)
