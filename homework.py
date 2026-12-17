from abc import ABC, abstractmethod
# H1 - Product
class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = max(0, price)

    @property
    def price(self):
        return self._price

    def discount(self, percent):
        if percent < 0 or percent > 100:
            return False
        self._price -= self._price * percent / 100
        return True


# H2 - Timer
class Timer:
    def __init__(self, seconds=0):
        self.seconds = max(0, seconds)

    def tick(self, step=1):
        self.seconds = max(0, self.seconds - step)

    def is_done(self):
        return self.seconds == 0


# H3 - Course
class Course:
    def __init__(self, title):
        self.title = title
        self.students = []

    def enroll(self, name):
        if name == "" or name in self.students:
            return False
        self.students.append(name)
        return True

    def count(self):
        return len(self.students)


# H4 - Notification
class Email:
    def send(self, message):
        return "Email: " + message


class SMS:
    def send(self, message):
        return "SMS: " + message


def notify_all(channels, message):
    results = []
    for channel in channels:
        results.append(channel.send(message))
    return results


# H5 - Library
class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def find(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None

    def long_titles(self):
        titles = []
        for book in self.books:
            if book.is_long():
                titles.append(book.title)
        return titles


# H6 - Abstract exporter
class Exporter(ABC):
    @abstractmethod
    def export(self, rows):
        pass


class TextExporter(Exporter):
    def export(self, rows):
        return "\n".join(rows)


class CsvExporter(Exporter):
    def export(self, rows):
        return ",".join(rows)
