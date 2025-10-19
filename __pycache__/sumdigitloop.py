n = input("Enter a number: ")
sum = 0

for digit in n:         # loop through each character
    sum = sum + int(digit)   # convert back to int and add

print("Sum is", sum)