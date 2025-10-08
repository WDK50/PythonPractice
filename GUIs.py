from ipywidgets import interact, interactive, fixed
import ipywidgets as widgets

def func(x):
    return x

interact(func, x=100)



from ipywidgets import interact, interactive, fixed
import ipywidgets as widgets

def func(x):
    return x

# interact(func, x=10)
# interact(func, x=True)

@interact(x=True, y=fixed(1.0))
def g(x,y):
    return (x,y)

from IPython.display import display

def f(a,b):
    display(a+b)
    return a+b

w = interactive(f, a=10, b=20)

type(w)

