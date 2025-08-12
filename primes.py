# program on primes within range
a=int(input("enter a range"))
n=int(input("enter n range"))
print("primes number between two intervals")
for i in range(a,n+1):
    for j in range(2,i):
        if(i%j==0):
            break
    else:
        print(i)
