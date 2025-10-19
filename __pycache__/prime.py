n = int(input("Enter a number: "))

if n <= 1:
    print("Not prime")
else:
    is_prime = True
    for i in range(2, int(n**0.5) + 1):  # check divisibility up to √n
        if n % i == 0:
            is_prime = False
            break

    if is_prime:
        print("Number is prime")
    else:
        print("Number is not prime")
 
