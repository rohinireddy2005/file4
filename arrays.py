from array import array
a=array('i',[10,20,30,40])
print("initial array is",a.tolist())
a.append(50)
print("printing array after adding:",a.tolist())
a.insert(3,700)
print("after insert maore than one element: ",a.tolist())
a.reverse()
print("Array after reversing: ",a.tolist())
