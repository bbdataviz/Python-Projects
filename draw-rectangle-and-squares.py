from math import sqrt, pow

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def __str__(self):
        return f'Rectangle(width={self.width}, height={self.height})'

    # Getter and Setter only as couple else NameError for 'width' and 'height'
    # Reason: setter trys to access the variable before the object is constructed
    
    @property
    def width(self):
        return self._width # needs underscore
    
    @width.setter
    def width(self, value):
        if value < 0:
            raise ValueError("Width cannot be negative")
        self._width = value

    @property
    def height(self):
        return self._height
    
    # when only implementing the setter:
    def set_width(self, value):
        self.width = value

    def set_height(self, value):
        self.height = value
    
    @height.setter
    def height(self, value):
        if value < 0:
            raise ValueError("Height cannot be negative")
        self._height = value

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

    def get_diagonal(self):
        return sqrt(pow(self.width, 2) + pow(self.height, 2))

    def get_picture(self):
        result = ''
        if self.width > 50 or self.height > 50:
            return 'Too big for picture.'
        for starline in range(self.height):
            result += f"{self.width * '*'}\n"
        return result

    def get_amount_inside(self, Rectangle):
        total_area = self.get_area()
        element_area = Rectangle.get_area()
        return total_area // element_area

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(width=side, height=side)

    def __str__(self):
        return f'Square(side={self.width})'

    def set_side(self, value):
        self.width = value
        self.height = value
    
    def set_width(self, value):
        self.width = value
        self.height = value

    def set_height(self, value):
        self.width = value
        self.height = value

rec = Rectangle(3,6)
sq = Square(5)

rec2 = Rectangle(10,3)
sq2 = Square(2)

print(rec)
print(sq)
print(rec.get_area())
print(sq.get_area())
print(rec.get_perimeter())
print(sq.get_perimeter())
print(rec.get_diagonal())
print(sq.get_diagonal())
print(rec2.get_picture())
print(sq2.get_picture())

print(rec.get_amount_inside(sq2))

rec2.width = 1
print(rec2)

rec2.set_width(9)
print(rec2)