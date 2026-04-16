# 1-mashq
class Student:
    def __init__(self):
        self.__grade = 0

    def set_grade(self, g):
        self.__grade = g

    def get_grade(self):
        return self.__grade
# 2-mashq
class Animal:
    def speak(self):
        print("Ovoz chiqardi")

class Dog(Animal):
    pass

d = Dog()
d.speak()
# 3-mashq
class Animal:
    def speak(self):
        print("Animal ovozi")

class Cat(Animal):
    def speak(self):
        print("Miyov")

c = Cat()
c.speak()
# 4-mashq
class A:
    def a(self):
        print("A")

class B:
    def b(self):
        print("B")

class C(A, B):
    pass

c = C()
c.a()
c.b()
# 5-mashq
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

for animal in [Dog(), Cat()]:
    animal.sound()
