# printing multiplication table of a given number
a=int(input("enter number"))
n=int(input("enter n number"))
print("multiplication table: ")
for i in range(1,n+1):
    print(f"{a}*{i}={a*i}")

