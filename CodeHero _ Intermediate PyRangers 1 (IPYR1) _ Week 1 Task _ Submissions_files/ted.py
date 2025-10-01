"""class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print(f"I am {self.name} and I am {self.age} years old")


ria = Dog("pit-bull", 30 )
ria.speak()


class Cat(Dog):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color


t = Cat("Tom", 67, "red")
t.speak()"""

'''
class Dog2:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def bark(self):
        return "Woof!"


# Creating an object of the Dog class

my_dog= Dog2("bark", "shout")
print(my_dog)
'''

'''
class Dog2:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def bark(self):
        return "Woof!"


# Creating an object of the Dog class

my_dog = Dog2("bark", "shout")
print(my_dog.name)
print(my_dog.bark())'''


class Car:
    def __init__(self, price):
        self.__speed = price  # Private attribute

    def get_speed(self):
        return self.__speed


my_car = Car(10)
print(my_car.get_speed())


class Car:
    def __init__(self):
        self.__speed = 0  # Private attribute

    def accelerate(self):
        self.__speed += 10

    def get_speed(self):
        return self.__speed


my_car = Car()
my_car.accelerate()
print(my_car.get_speed())


class Payment:
    def __init__(self, price):
        self.__final_price = price + price * 0.1  # the final price attribute is public

    '''def get_final_price(self):
        return self.__final_price

    def set_final_price(self, discount):
        self.__final_price = self.__final_price - (self.__final_price * discount / 100)
'''


book = Payment(10)
book.__final_price = 0
# book.set_final_price(10) # this is to change the protected data in final price
print(book.__final_price)
# print(book.get_final_price())

'''
# Polymorphism
class Animal:
    def sound(self):
        pass


class Dog:
    def sound(self):
        return "Woof!"


class Cat:
    def sound(self):
        return "Meow!"


def make_sound(animal):
    return animal.sound()


my_dog = Dog()
my_cat = Cat()

print(make_sound(my_dog))  # Output: 'Woof!'
print(make_sound(my_cat))  # Output: 'Meow!'
'''


class French:
    def say_hello(self):
        print("Bonjour")


class English:
    def say_hello(self):
        print("Hello")


def intro(lang):
    lang.say_hello()


Darren = French()
Nif = English()

intro(Darren)
intro(Nif)

'''

 #Implementing inheritance to create subclasses of shapes like circle and rectagnle inheriting from   a superclass shape.
import math
class Shape:
    def __init__(self, color):
        self.color = color
    def get_color(self):
        return self.color
    def set_color(self, color):
        self.color = color
    def area(self):
        pass
    def perimeter(self):
        pass
class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius
    def area(self):
        return math.pi * self.radius**2
    def perimeter(self):
        return 2 * math.pi * self.radius
class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
circle = Circle("red", 5) print("Circle Color:", circle.get_color()) print("Circle Area:", circle.area()) print("Circle Perimeter:", circle.perimeter())
rectangle = Rectangle("blue", 4, 6) print("\nRectangle Color:", rectangle.get_color()) print("Rectangle Area:", rectangle.area()) print("Rectangle Perimeter:", rectangle.perimeter())
'''
