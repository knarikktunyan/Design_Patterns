from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, person, property_name):
        pass


class Person:


    def __init__(self, age):
        self._age = age
        self._observers = []

    def subscribe(self, observer: Observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def unsubscribe(self, observer: Observer):
        if observer in self._observers:
            self._observers.remove(observer)

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if self._age == value:
            return
        self._age = value
        for observer in self._observers.copy():
            observer.update(self, "age")


class ConsoleAgeObserver(Observer):
    def update(self, person, property_name):
        print(f"The person's {property_name} is now {person.age}.")


class BirthdayObserver(Observer):
    def update(self, person, property_name):
        print(f"Happy birthday! You are now {person.age}.")


if __name__ == "__main__":
    person = Person(20)
    console = ConsoleAgeObserver()
    birthday = BirthdayObserver()
    person.subscribe(console)
    person.subscribe(birthday)

    person.age = 21
    person.age = 21
    person.unsubscribe(birthday)
    person.age = 22
