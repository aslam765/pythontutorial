n=input("enter a string")
vowels="aeiouAEIOU"
count=0
for ch  in  n:
    if ch in vowels:
       count=count+1
print("number of vowels",count)        