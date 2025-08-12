#program on operators
print("program on operators")
a=5+2*(3-1)+10//5
b=5+2*(3-1)+10/5
c=50
#airthmetic operations
d=c+10#addition
e=c/2#divison gives float
f=c%4#reminder
g=c-3-e#subtraction
h=20
r=h**2
print(r)#gives power calculation 2cube like
#assignment operator
h/=10
l=23
l+=2
m=10
m*=40
print(m)
print(l)
print(h)
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)
print(g)
#relational operators
print(a>b)
print(c<=d)
print((e+1)!=f)
print(a>=b)
print(a<=b)
print(a==b)
print(a!=b)
#logical operator
print((a>c)and(b>d))
print((b<=c)or(e!=f))
f1,f2=10,20
#bitwise operator
#&->t-t=t
#|->f-f=f
print(f1&f2)
print(f1|f2)
print(f1^f2)
print(f1<<3)#leftshift
print(f2>>2)#right shift
print(~f1)#complement
print(~f2)
print("topic identity operator")
i1=5
i2='5'
i3=20
i4='20'
#identity operator
print(i1 is i2)
print(i3 is not i4)
print(i2 is i4)
print(i1 is i3)
print(i1 is not i4)
print(id(i1))
print(id(i3))
print(id(i2))
print(id(i4))
i5=5
i6=7
print(i5 is i6)
print(i5 is not i6)
print(id(i5)==id(i6))
print(i1 is i5)
print("same data type same value stores value in same adress")
print("topic membership operator helps to check character present or not")
str='rohini'
#membership operator
print('i' in str)
print('ni' in str)
print('y' not in str)
print('h' not in str)
l=[1,-10,3,5,"rohini"]
print('rohini' in l)
print(3 not in l)
print('o' in l)
print('I' in l)
# ternary operator
a=int(input("enter a value"))
b=int(input("enter b value"))
print(a," is minimum") if a < b else (b,"is minimum")







