rows = int(input("Enter number of rows: "))

for i in range(1, rows+1):      # Outer loop for each row
    for j in range(i):           # Inner loop for printing stars in a row
        print("*", end=" ")
    print()                      # Move to next line after each row
