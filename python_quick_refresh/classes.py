class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def width(self):
        self._width = self.width

    @width.setter
    def width(self, width):
        if width < 0:
            raise ValueError("width cannot be negative")
        self._width = width

    @property
    def height(self):
        self._height = self.height

    @height.setter
    def height(self, height):
        if height < 0:
            raise ValueError("height cannot be negative")
        self._height = height

    def __call__(self, *args, **kwargs):
        # print(f"call dunder method called! {self.width} {self.height}")
        print(id(self))

    # def area(self):
    #     return self.width * self.height
    #
    # def perimeter(self):
    #     return 2 * self.width + 2 * self.height

    def __repr__(self):
        return f"Rectangle({self.width}, {self.height})"

    def __str__(self):
        return f"Rectangle({self.width}, {self.height})"

    def __eq__(self, other):
        if isinstance(other, Rectangle):
            return (self.width, self.height) == (other.width, other.height)
        return False

    def __lt__(self,other):
        if isinstance(other, Rectangle):
            return (self.width, self.height) < (other.width, other.height)

    def __gt__(self,other):
        if isinstance(other, Rectangle):
            return (self.width, self.height) > (other.width, other.height)



r1 = Rectangle(5, -5)

