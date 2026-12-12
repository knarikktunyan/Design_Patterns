from abc import ABC, abstractmethod


class Color(ABC):


    @abstractmethod
    def fill(self, shape_name):
        pass


class Red(Color):
    def fill(self, shape_name):
        return f"Filling the {shape_name} with red."


class Blue(Color):
    def fill(self, shape_name):
        return f"Filling the {shape_name} with blue."


class Shape(ABC):


    def __init__(self, color: Color):
        self._color = color

    @abstractmethod
    def draw(self):
        pass


class Circle(Shape):
    def draw(self):
        return self._color.fill("circle")


class Square(Shape):
    def draw(self):
        return self._color.fill("square")


if __name__ == "__main__":
    red, blue = Red(), Blue()
    for shape in (Circle(red), Circle(blue), Square(red), Square(blue)):
        print(shape.draw())
