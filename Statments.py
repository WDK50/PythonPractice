playlist=[1,2,3,4,5,6,7,8,9]
for num in playlist:
    #check for even
    if num % 2 == 0:
        print(f'Even Number:{num}')
    else:
        print(f'Odd Number:{num}')

list_sum = 0

for num in playlist:
    list_sum = list_sum + num

print(list_sum)

d = {'k4': 4, 'k5' : 5, 'k6' : 6}

for key, value in d.items():
    print(value)

mylist1 = [1,2,3]
mylist2 = ['a','b','c']
mylist3 = ['1a','2b','3c']

for item in zip(mylist1, mylist2, mylist3):
    print(item)
mylist = [1,2,3,4,5]
mylist = [num**2 for num in range(0,11)]
print(mylist)

celcius = [0,10,20,35.4]
fahrenheit = []

for temp in celcius:
    fahrenheit.append(((9/5)*temp + 32))
print(fahrenheit)