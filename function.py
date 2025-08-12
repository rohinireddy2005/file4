#write a program to define a fn with multiple
#return values
def operation(a,b):
    c=a+b
    d=a-b
    e=a/b
    f=a*b
    return c,d,e,f
a=(int(input("enter a values:")))
b=(int(input("enter b values: ")))
add,sub,mult,div=operation(a,b)
print(f"addition of {a} and {b} :{add}")
print(f"subtraction of {a} and {b} :{sub}")
print(f"multiplication of {a} and {b} : {mult}")
print(f"division of {a} and {b} : {div}")




































