def gen_odd():
    num = 1
    while(num<=10):
        yield num
        num+=2

odd = gen_odd()
print(type(odd))
print(next(odd))
print(next(odd))
print(next(odd))
print(next(odd))
print(next(odd))


easy = [x**3 for x in range(11) if x%2==0]
print('Cubes',easy)