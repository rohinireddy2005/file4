# builtin function by list
numbers=[10,20,30,40,50,60]
print(numbers)
#to remove ,del also used->1
del numbers[0]
print(numbers)
numbers.remove(30)
print(numbers)
fruit=["apple","banana","grapes","mango","guava","orange"]
fruit.remove("orange")
print(fruit)
#max,min->2
print(max( numbers))
print(min(numbers))
# to remove specific element from index->pop->3
print(numbers.pop(2))#if index not specifies pops last
print(numbers)
#for sort->4
fruit.sort()
print(fruit)
#for reversing-->5
fruit.reverse()
print(fruit)
#fruits copy-->6
c=fruit.copy()
print(c)