n=input("enter a string")
rev=""
for ch in n:
    rev=ch+rev
print(rev)    
if rev==n:
    print("palendrome")
else:
    print("not palendrome")    