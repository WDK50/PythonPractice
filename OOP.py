class Sample():
    pass

my_sample = Sample()

print(type(my_sample))


class Dog():
    species = 'Mammal'
    def __init__(self, breed, name, spots):
        # Attributes
        # We take in the argument
        # We assign it using self.attribute_name
        self.breed = breed
        self.name = name

        # Expects boolean True/False
        self.spots = spots


my_dog = Dog(breed='Chihuahua', name='Bonnie', spots=True)

print(type(my_dog))
print(my_dog.breed)
print(my_dog.species)


class Circle():
    # CLASS OBJECT ATTRIBUTE
    pi = 3.14

    def __init__(self, radius=1):
        self.radius = radius
        self.area = radius * radius * self.pi

    # METHOD
    def get_circumference(self):
        return self.radius * self.pi * 2


my_circle = Circle(30)

print(my_circle.pi)
print(my_circle.area)
print(my_circle.get_circumference())

class Shape(Circle):
    pi = 3.14

    def __init__(self, radius=1):
        Circle.__init__(self)
        self.radius = radius
        self.area = radius * radius * self.pi * 2

    # METHOD
    def get_circumference(self):
        return self.radius * self.pi * 4


my_shape = Shape(20)
print(my_shape.area)
print(my_shape.get_circumference())


class Book():

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} by {self.author} at {self.pages}"

    def __len__(self):
        return self.pages

    def __del__(self):
        print('A book object has been deleted')

b = Book('Python rocks', 'Jose', 200)

print(b)
print(len(b))
del(b)
print(b)


