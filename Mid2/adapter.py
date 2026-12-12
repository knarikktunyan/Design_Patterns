from abc import ABC, abstractmethod


class Shape(ABC):


    @abstractmethod
    def bounding_box(self):
        pass


class TextView:


    def __init__(self, x, y, width, height):
        self._origin = (x, y)
        self._extent = (width, height)

    def get_origin(self):
        return self._origin

    def get_extent(self):
        return self._extent


class TextShape(Shape):


    def __init__(self, text_view):
        self._text_view = text_view

    def bounding_box(self):
        x, y = self._text_view.get_origin()
        width, height = self._text_view.get_extent()
        return (x, y), (x + width, y + height)


class DrawingEditor:
    def show_bounds(self, shape: Shape):
        bottom_left, top_right = shape.bounding_box()
        print(f"Selected shape bounds: {bottom_left} to {top_right}")


if __name__ == "__main__":
    text_view = TextView(x=10, y=20, width=80, height=15)
    DrawingEditor().show_bounds(TextShape(text_view))
