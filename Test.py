print(hex(1024))
print(bin(1024))

print(round(5.23222,2))
s = 'hello how are you Mary, are you feeling okay?'
print(s.islower())
print(s.isupper())
print(s.count('e'))

set1 = {2,3,1,9,6,8}
set2 = {3,1,7,5,4,8}
print(set1.difference(set2))
print(set1.union(set2))

print({x: x ** 3 for x in range(5)})

list1 = [1,2,3,4]
list1.reverse()
print(list1)
list1.sort()
print(list1)

try:
    for i in ['a','b','c']:
      print(i**2)
except:
    print('Error Found!!')

try:
      x = 5
      y = 0
      z = x/y
      # print(z)
except:
      print("Except Found !")
finally:
       print("All is Well")


def sqr():
    while True:
        try:
            num=int(input('Enter a Number: '))
        except:
            print('Wrong Number\n !!')
            continue
        finally:
            print(num**2)

            break

sqr()