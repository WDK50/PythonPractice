def say_hello(nAME='NAME'):
    print('Welcome ' + nAME)

say_hello('Khawaja ')

def dog_check(mystring):
    if 'dog' in mystring:
        return True
    else:
        return False
print(dog_check('My cat ran away with a dog'))

def check_even(num):
    return num%2 == 0

mynums = [1,2,3,4,5,6,7,8,9]

print(list(filter(check_even, mynums)))

name = 'THIS IS A GLOBAL STRING'


def greet():
    # ENCLOSING
    namE = 'Sammy'
    print(namE)

    def hello():
        # LOCAL
        name = 'I AM A LOCAL'

        print('Hello ' + name)

    hello()
greet()

x = 500
def func():
    global x
    print(f'X is {x}')

    # LOCAL REASSIGNMENT!
    x = 2000

    print(f'I JUST LOCALLY CHANGED X TO {x}')

func()
print(x)

def myfunc(a,b):
    # Return 5% of the sum of a and b
    return int(sum ((a,b)) * 0.05)

print(myfunc(1400,600))
def net_price(list_price, discount=0, tax=0.1): #Default Arguments
   return list_price * (1 - discount) * (1 - tax)

print(int(net_price(500)))
print(net_price(500, 0.1))
print(net_price(500, 0.1, 0))
def greet(*args):
    for greet in args:
        print(f"Hello, {greet}!")

greet("Alice", "Bob", "Charlie","Jane","Willey")

def makeSentence(**words): #kwargs
    sentence = 'All '
    for word in words.values():
        sentence += word
    return sentence

print('Sentence:', makeSentence(a='Kwargs ', b='are ', c=' \t awesome!'))