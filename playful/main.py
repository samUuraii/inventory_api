class Car:
    def __init__(self, headlights: bool, breaklights: bool, engineState: str):
        self.headlights = headlights
        self.breaklights = breaklights
        self.engineState = engineState
    
    def run(self):
        self.engineState = "running"
        print(self.engineState)
    
    def stop(self):
        self.engineState = "stopped"
        print(self.engineState)
    
    def changeHeadlights(self, headlights: bool):
        self.headlights = headlights
    
    def changeBreaklights(self, breaklights: bool):
        self.breaklights = breaklights
    
class Toyota(Car):
    def __init__(self, headlights, breaklights, engineState, make):
        super().__init__(headlights, breaklights, engineState)
        self.make = make
    
# *args are tuples which are immutable
def add_numbers(*args):
    print(args) # All extra args as a tuplre
    return sum(args)

print(add_numbers())

# **kwargs are dictionaries
def print_info(**kwargs):
    print(kwargs)
    for key, value in kwargs.items():
        print(f'{key}: {value}')

print_info(name="laptop", price=999.99, in_stock=True)

#Unpacking Lists/Tuples
def add(a,b,c) -> int:
    return a + b + c

numbers = [3,4,5]
print(add(*numbers)) # * unpacks the list into separate arguments

# Unpacking dictionaries
def show_product(name, price):
    print(f"{name} - ${price}")

data = {"name": "laptop", "price": 999.99}
show_product(**data)

# Bundling everything together
def log_request(**kwargs):
    print("Request log: ", kwargs)

params = {"method": "GET", "endpoint": "/products", "status": 200}

log_request(**params) #Destructure params and pass the obj.values() to the function