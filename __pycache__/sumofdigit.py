




n = int(input("Enter a number: "))
sum = 0

while n > 0:
    digit = n % 10      # extract last digit
    sum = sum + digit   # add to sum
    n = n // 10         # remove last digit

print("Sum is", sum)
