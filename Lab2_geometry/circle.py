# För att räkna area och omkrets
import math

class Circle:

    """ En class som skapar en cirkel i 2D """
    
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
    def grith(self) -> float:
        return 2 * math.pi * self.radius

    # För att kunna röra dx i x led och dy i y led
    def move_circle(self, dx: float, dy: float):
        if not all (isinstance(v, (int, float))for v in [dx, dy]):
            raise TypeError("dx och dy ska vara siffror")
        
        self.dx += dx
        self.dy += dy

    """ Jämförelser och olika tester för koden"""

    # Jämföra två cirklar
    def __eq__(self, other) -> bool:
        if isinstance(other, Circle):
            raise math.isclose(self.radius, other.radius)
        return False

print(Circle.area)
