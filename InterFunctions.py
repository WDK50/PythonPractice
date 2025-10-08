#1-Helper Function you define a small function inside another, purely to break a complex task into steps

def process_data(data):
    def clean(x):        # ← intermediate helper
        return x.strip().lower()

    def transform(x):    # ← another helper
        return x.replace(" ", "_")

    cleaned = [clean(item) for item in data]
    return [transform(item) for item in cleaned]

raw = [" Alice  ", "BoB ", " CHARLIE"]
print(process_data(raw))
# ['alice', 'bob', 'charlie'] → then ['alice','bob','charlie']

# 2. Decorator Wrappers:you define an intermediate “wrapper” that sits between the caller and the original function
import time

def timed(fn):
    def wrapper(*args, **kwargs):      # ← the intermediate function
        start = time.time()
        result = fn(*args, **kwargs)   # call the original
        elapsed = time.time() - start
        print(f"{fn.__name__} took {elapsed:.4f}s")
        return result
    return wrapper                     # return that intermediate

@timed
def slow_add(a, b):
    time.sleep(0.5)
    return a + b

print(slow_add(2, 3))
# slow_add took 0.5001s
# 5

# 3. Functions Returned by Other Functions
# Any time a function returns another function, the returned one is an intermediate you can call later:
def make_multiplier(n):
    def multiply(x):     # ← intermediate, a closure over `n`
        return x * n
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))   # 10
print(triple(5))   # 15
