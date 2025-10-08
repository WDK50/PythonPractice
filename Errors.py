def add(n1, n2):
    print(n1+n2)

add(10, 20)

# num1 = 30
# num2 = input("Enter a Number: ")
# add(num1,num2)


try:
    f = open('testfile', 'w')
    f.write('Write a test line')
except TypeError:
    print("There was a type error!")
except OSError:
    print('Hey you have an OS Error')
finally:
    print('I always run')


def ask_for_int():
    while True:

        try:
            result = int(input("Please provide number: "))
        except:
            print("Whoops! That is not a number")
            continue
        else:
            print("Yes thank you")
            break

ask_for_int()