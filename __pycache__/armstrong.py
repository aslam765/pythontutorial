n = input("Enter a number: ")   # keep as string
power = len(n)                  # number of digits
sum = 0

for digit in n:
    sum = sum + int(digit) ** power

if sum == int(n):
    print("Number is Armstrong")
else:
    print("Number is not Armstrong")
