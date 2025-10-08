class Engine:
    def __init__(self, displacement):
        self.displacement = displacement

    def start(self):
        print(f"{self.displacement}L engine roars to life!")

class Car:
    def __init__(self, make, model, engine):
        self.make   = make
        self.model  = model
        self.engine = engine   # Car has-a Engine

    def start(self):
        # delegate the start behavior to the engine
        self.engine.start()
        print(f"{self.make} {self.model} is now running.")

my_engine = Engine(2.0)
my_car    = Car("Honda", "Civic", my_engine)
my_car.start()
