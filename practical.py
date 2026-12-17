"""Practical OOP exercises OOP.1-OOP.10 from the supplied course PDF."""

from abc import ABC, abstractmethod
from math import pi


# OOP.1 — Book
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        return f"{self.title} — {self.author} ({self.pages})"

    def is_long(self):
        return self.pages > 300


# OOP.2 — Counter
class Counter:
    def __init__(self, start=0):
        self.value = start

    def increase(self, step=1):
        self.value += step
        return self.value

    def reset(self):
        self.value = 0


# OOP.3 — Find long books
def long_titles(books):
    return [book.title for book in books if book.is_long()]


# OOP.4 — Virtual Pet
class Pet:
    def __init__(self, name, energy=50):
        self.name = name
        self._energy = self._clamp(energy)

    @staticmethod
    def _clamp(value):
        return max(0, min(100, value))

    @property
    def energy(self):
        return self._energy

    def rest(self):
        self._energy = self._clamp(self._energy + 20)
        return self._energy

    def play(self):
        self._energy = self._clamp(self._energy - 15)
        return self._energy


# OOP.5 — Wallet
class Wallet:
    def __init__(self, balance=0):
        self._balance = max(0, balance)

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        self._balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance:
            return False
        self._balance -= amount
        return True


# OOP.6 — Animal family
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        return f"{self.name}, age {self.age}"

    def make_sound(self):
        return "..."


class Dog(Animal):
    def make_sound(self):
        return "Woof"


class Cat(Animal):
    def make_sound(self):
        return "Meow"


class Bird(Animal):
    def __init__(self, name, age, can_fly):
        super().__init__(name, age)
        self.can_fly = can_fly

    def make_sound(self):
        return "Chirp"

    def fly(self):
        return "Flying" if self.can_fly else "Cannot fly"


# OOP.7 — Sound report
def sound_report(animals):
    return [f"{animal.name}: {animal.make_sound()}" for animal in animals]


# OOP.8 — Shelter registry
class Shelter:
    def __init__(self):
        self._animals = []

    def add(self, animal):
        self._animals.append(animal)

    def names(self):
        return [animal.name for animal in self._animals]

    def sounds(self):
        return sound_report(self._animals)

    def remove(self, name):
        for index, animal in enumerate(self._animals):
            if animal.name == name:
                self._animals.pop(index)
                return True
        return False


# OOP.9 — Abstract shape
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return pi * self.radius ** 2


def total_area(shapes):
    return sum(shape.area() for shape in shapes)


# OOP.10 — Factory and class counter
class Ticket:
    total = 0

    def __init__(self, name):
        self.name = name
        Ticket.total += 1

    @classmethod
    def from_text(cls, text):
        return cls(text.strip())

    @staticmethod
    def valid_name(text):
        return bool(text.strip())
