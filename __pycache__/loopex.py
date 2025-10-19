n = int(input("Enter a number: "))

for i in range(2, 21):
    if n % i == 0:
        print(f"{n} is divisible by {i}")
        break  # stop at first divisible
else:
    print(f"{n} is not divisible by any number from 2 to 20")
