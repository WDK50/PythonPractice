class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):           # Dog inherits from Animal
    def bark(self):
        print("Dog barks")

# Usage
d = Dog()
d.speak()   # Inherited from Animal
d.bark()    # Defined in Dog

# Override Parent Class
class Animal:
    def speak(self):
        print("Animal speaks")

class Horse(Animal):
    def speak(self):
        print("HaHaHa")
# c = Cat()
h = Horse()
a = Animal()
# c.speak()  # Meow
h.speak()
a.speak()

class Person:
    def __init__(self, name):
        self.name = name

    def show(self):
        print("Name:", self.name)

class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)       # call Person's __init__
        self.salary = salary

    def show(self):
        super().show()               # call Person's show
        print("Salary:", self.salary)

e = Employee("Ayesha", 50000)
e.show()
