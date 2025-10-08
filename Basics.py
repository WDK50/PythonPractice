x = 5
y = 9.7
print(x,y)
z=type(y)
print(z)
print(x+y)
print(2+1)
print(2-1)
print(2*2)
print(4/2)
print(45%9)
print(2**4)

my_income = 1000
tax_rate = 0.1
my_taxes = my_income * tax_rate
print("My Taxes :" , my_taxes)

a= "Pakistan "
b= "Zindabad"
print(a+b)
print("\n\tPakistan\n\n")

myStr = "I Love Sargodha!"
print(myStr)
print(myStr[2])
print(myStr[1:])
print(myStr[:4])
print(myStr[1:5])
print(myStr[::3])
print(myStr[2:9:3])
print(myStr.upper())
print(myStr.lower())
print(myStr.split('o'))
print(myStr[1:11:2])
print('::',myStr[::-1])
print(':',myStr[:-1])
letter = 'z'
print(letter*10)

print('The {2} {1} {0}'.format('fox', 'brown', 'quick'))
name = "Sten"
print(f'Hello, his name is {name}')

list_arr = [2,6,4,8,10]
# list_arr.pop()
print(list_arr)
list_arr.sort()
print(list_arr)

my_dict = {'key1':'value1', 'key2':'value2'}
print(my_dict['key1'])

d = {'k1':123, 'k2':[0,1,2], 'k3':{'insideKey':100}}
print(d['k2'][2])

t = (1,2,5,1,4,1,3)
print(type(t))
print(t.count(1))
print(t.index(4))

myset = set()
myset.add(10)
print(myset)
mylist = [1,1,1,1,2,2,2,2,3,3,3,3,3]
set(mylist)
print(mylist)


print(1>2)
print(4==4)