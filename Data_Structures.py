#List: Mutable and Mixed Datatype
list1 = ['Welcome',2,'Pakistan','5pm',41.25]
list2 = [['a',1],['b',2],['c',3]]
list3 = [1,3,5,7,9]
print(list1)
print(list2)
print(list1[0])
print(list2[0])
print(list1[-1])
print(list2[-1])
print(list1+list2) #Concatenation:+
print(list3*5) #Repitition:*
print(1 in list3) #Membership:in
print(list3[0:5:2]) #Slicing:[start:stop:jump]
print(list3[-1]) #Slicing:[start:stop:jump]


#Dict: Key-Value pair and Mutable
dict1 = {1:'a',2:'b',3:'c',4:'d'}
print(dict1.get(3))


#Stack: Last-In-First-Out (LIFO) principle.
stack = []

# Push
stack.append('A')
stack.append('B')
stack.append('C')
stack.append('D')
print("Stack: ", stack)

# Peek
topElement = stack[-1]
print("Peek: ", topElement)

# Pop
poppedElement = stack.pop()
print("Pop: ", poppedElement)

# Stack after Pop
print("Stack after Pop: ", stack)

# isEmpty
isEmpty = not bool(stack)
print("isEmpty: ", isEmpty)

# Size
print("Size: ",len(stack))

#Tuple: Immutable
t1 = (1, 2, 3, 4)

# Create a tuple from a list the tuple() constructor
t2 = tuple([1, 2, 3, 4, 5])

# Create a tuple using the tuple() constructor
t3 = tuple([1, 2, 3, 4, 5, 6])
# t1[0] = 1
# Print out tuples
print(f"Tuple t1: {t1}")
print(f"Tuple t2: {t2}")
print(f"Tuple t3: {t3}")
working_hours = {("Rebecca", 1): 38, ("Thomas", 2): 40}
print(working_hours)

