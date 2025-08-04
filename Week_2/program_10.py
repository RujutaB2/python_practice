# Number of rows for the upper half
n = 5

# Upper triangle
for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()

# Lower triangle
for i in range(n - 1, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()
