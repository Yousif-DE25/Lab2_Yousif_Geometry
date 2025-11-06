# För att räkna area och omkrets
import math

class Circle:

    """ En class som skapar en cirkel"""
    
    # Börjar med att skapa x och y med en radie
    def __init__(self, x: float = 0, y: float = 0, radius: float = 1):
        if not all(isinstance(v, (int, float)) for v in [x, y, radius]):
            raise TypeError("x, y samt radius ska vara siffror.")
        if radius <= 0:
            raise ValueError("Radien ska vara mer än 0")
        
        self.x = x
        self.y = y
        self.radius = radius

    @property
    # För att kunna beräkna cirkelns area
    def area(self) -> float:
        return math.pi * self.radius ** 2
    
    @property
    # Här beräknas cikelns omkrets
    def perimeter(self) -> float:
        return 2 * math.pi * self.radius

    # För att kunna röra dx i x led och dy i y led
    def translate(self, dx: float, dy: float):
        if not all (isinstance(v, (int, float))for v in [dx, dy]):
            raise TypeError("dx och dy ska vara siffror")
        
        self.x += dx
        self.y += dy

    # Visar True ifall cirkeln är en enhetscirkel alltså, radie = 1 och centrum = 0/origo
    def is_unit_circle(self):
        return math.isclose(self.radius, 1) and self.x == 0 and self.y == 0

    """ Jämförelser operatorer, tester för koden"""

    # Jämföra två cirklar med dess radie
    def __eq__(self, other) -> bool:
        if isinstance(other, Circle):
            return math.isclose(self.radius, other.radius)
        return False
    
    # Visar True ifall cirkelns area är mindre än den andra
    def __lt__(self, other) -> bool:
        if isinstance(other, Circle):
            return  self.area < other.area
        return NotImplemented
    
    # Ifall cirkelns area är större än den andra
    def __gt__(self, other) -> bool:
        if isinstance(other, Circle):
            return self.area > other.area
        return NotImplemented
    
    # Visar True ifall cirkelns area är mindre eller likamed den andra
    def __le__(self, other) -> bool:
        if isinstance(other, Circle):
            return self.area <= other.area
        return NotImplemented

    # Ifall cirkelns area är större eller likamed den andra
    def __ge__(self, other) -> bool:
        if isinstance(other, Circle):
            return self.area >= other.area
        return NotImplemented
    
    # Returnerar en text 
    def __str__(self) -> str:
        return f"Cirkel (center = ({self.x}, {self.y}), radius = {self.radius})"
    
    # Returnerar en mer teknisk och objektiv text
    def __repr__(self) -> str:
        return f"Cirkel (x = {self.x}, y = {self.y}, radius = {self.radius})" 

print(Circle.area)
