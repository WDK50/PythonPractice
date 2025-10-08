def hello():
     print('Hello!')

hello()
# del hello
hello()


def hello(name='Jose'):
    print('The hello() function has been executed!')

    def greet():
        return '\t This is the greet() func inside hello!'

    def welcome():
        return '\t this is welcome() func inside hello!'

    print("I am going to return a function! !")

    if name == 'Jose':
        return greet
    else:
        return welcome


my_new_func = hello('Jose')

print(my_new_func())
print('NEXT')

def other(some_def_func):
    print('Other code runs here!')
    print(some_def_func())

hello
hello()
other(hello)


def new_decorator(original_func):
    def wrap_func():
        print('Some extra code, before the original function')

        original_func()

        print('Some extra code, after the original function!')

    return wrap_func
@new_decorator
def func_needs_decorator():
    print("I want to be decorated!")

func_needs_decorator()


def create_cubes(n):
    result = []
    for x in range(n):
        result.append(x**3)
    return result

print(list(create_cubes(5)))


def myFunc():
    # return 100
    yield "Hello"
    yield 51
    yield "Good Bye"


x = myFunc()

for z in x:
    print(z)


s = 'hello'

for letter in s:
    print(letter)

s_iter = iter(s)
print(next(s_iter))
print(next(s_iter))
print(next(s_iter))
print(next(s_iter))
print(next(s_iter))
