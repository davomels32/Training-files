


class Dog :
    def __init__(self, name):
        self.name = name

    def speak (self):
        print("Hi I am", self.name)



tim =Dog("Tim")
fred = Dog("Fred")
tim.speak()
fred.speak()

class Dog :
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def speak (self):
        print("Hi I am", self.name, "and I am", self.age, "Years old")


    def add_weight (self, weight):
        self.weight = weight


tim =Dog("Tim", 45)
fred = Dog("Fred",3)
tim.speak()
fred.speak()

tim.add_weight(45)

print(fred.weight)