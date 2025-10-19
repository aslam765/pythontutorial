numbers = []   # empty list

for i in range(10):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

max_num = max(numbers)
min_num = min(numbers)

print("Maximum number:", max_num)
print("Minimum number:", min_num)
