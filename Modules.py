import timeit
from collections import OrderedDict
from collections import Counter
from collections import defaultdict
import datetime
import pdb

arr = [1,1,1,1,1,1,12,12,2,2,2,23,3,3,3,4,4,4,44]
count = Counter(arr)
print(count)

s = 'How many times at does at each word show up at this sentence at show at show up up and tell me me me'
words = s.split()

print(Counter(words))
c = Counter(words)
print(c.most_common(2))

print(sum(c.values()))

d = defaultdict(object)

print(d['three'])


# d = OrderedDict()

d['a'] = 1
d['b'] = 2
d['c'] = 3
d['d'] = 4
d['e'] = 5

for k,v in d.items():
    print(k,v)

d1 = OrderedDict()
d1['a'] = 1
d1['b'] = 2

d2 = OrderedDict()
d2['b'] = 2
d2['a'] = 1

print (d1 == d2)

from collections import namedtuple

Dog = namedtuple('Dog', 'age breed name')

sam = Dog(age=2, breed='Lab', name='Sammy')

print(sam)


t = datetime.time(5,25,1)

print (t)

t = datetime.time(5,25,1)

print (t)

today = datetime.date.today()

print(today)


x = [1,3,4]
y = 2
z = 3

result = y + z
print(result)

pdb.set_trace()

result2 = y + x
print(result2)

(timeit.timeit('"-".join(str(n) for n in range(100))',number=10000))

