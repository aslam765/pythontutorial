names = []  # list to store names

for i in range(5):
    n = input(f"Enter name {i+1}: ")  # remove extra quote
    names.append(n)

print(names)
