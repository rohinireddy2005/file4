#program on counting no of vowels in a string
a=input("enter string:")
vowels=input("enter vowels")
count=0
for i in a:
    if i in vowels:
        count=count+1
print(count)