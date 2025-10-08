def ran_check(num, low, high):
    # Check if num is between low and high (including low and high)
    if num in range(low, high + 1):
        print('{} is in the range between {} and {}'.format(num, low, high))
    else:
        print('The number is outside the range.')


# Check
ran_check(9, 2, 7)


def up_low(s):
    d={'upper':0, 'lower':0}
    for c in s:
        if c.isupper():
            d['upper']+=1
        elif c.islower():
            d['lower']+=1
        else:
            pass
    print('Original String : ', s)
    print('No. of Upper case characters : ', d['upper'])
    print('No. of Lower case characters : ', d['lower'])

s = 'Hello Mrs. Rogers, how are you this fine Tuesday?'
up_low(s)

def unique_list(l):
    x = []
    for a in l:
        if a not in x:
            x.append(a)
    return x

print(unique_list([1,1,1,1,2,2,3,3,3,3,4,5]))



def multiply(numbers):
    total = numbers[0]
    for x in numbers:
        total *= x
    return total
print(multiply([1,2,-3,-4]))

def palindrome(s):
    return s == s[::-1]

print(palindrome('helleh'))

import string

def ispangram(str1, alphabet=string.ascii_lowercase):
    alphaset = set(alphabet)
    return alphaset <= set(str1.lower())
print(ispangram("The quick brown fox jumps over the laz dog"))


s = 'hello'

s = iter(s)

print(next(s))
print(next(s))
print(next(s))
print(next(s))
print(next(s))
