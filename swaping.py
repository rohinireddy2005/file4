#swaping two numbers without temp
#method1
a=int(input("enter a value"))
b=int(input("enter b value"))
2a,b=b,a
print("a value is",a)
print("b value is",b)
#method2
x=int(input("enter x value"))
y=int(input("enter y value"))
x=x+y
y=x-y
x=x-y
print("x value",x)
print("y value",y)