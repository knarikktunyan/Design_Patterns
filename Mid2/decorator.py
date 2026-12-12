from abc import ABC, abstractmethod


class Component(ABC):
    @abstractmethod
    def draw(self):
        pass


class Circle(Component):
    def draw(self):
        print("Drawing a circle")


class Square(Component):
    def draw(self):
        print("Drawing a square")


class Decorator(Component):


    def __init__(self, component: Component):
        self._component = component

    def draw(self):
        self._component.draw()


class Colored(Decorator):
    def __init__(self, component: Component, color):
        super().__init__(component)
        self._color = color

    def draw(self):
        super().draw()
        print(f"Adding color {self._color}")


class Bordered(Decorator):
    def __init__(self, component: Component, width):
        super().__init__(component)
        self._width = width

    def draw(self):
        super().draw()
        print(f"Adding a border of width {self._width}")


if __name__ == "__main__":
    circle = Circle()
    Bordered(Colored(circle, "red"), 5).draw()

    print()
    Colored(Bordered(circle, 5), "red").draw()

    print()
    Bordered(Square(), 3).draw()
