class Rectangle:
    
    """En class som skapar en rektangel"""

    def __init__(self, x: float = 0, y: float = 0, width: float = 1, height: float = 1):
        # Skapar ett centrum (x,y) till rektangel, samt en given bredd och höjd
        if not all(isinstance(v, (int, float)) for v in[x, y, width, height]):
            raise TypeError("x, y, width och height måste vara siffror")
        if width <= 0 or height <= 0:
            raise ValueError("width och height ska vara mer än 0")
        
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    @property
    # beräknar rektangelns area
    def area(self) -> float:
        return self.width * self.height
    
    @property
    # beräknar rektangelns omkrets
    def perimeter(self) -> float:
        return 2 * (self.width + self.height)
    
    # För att kunna flytta på rektangeln
    def translate(self, dx: float, dy: float) -> None:
        if not all(isinstance(v, (int, float)) for v in [dx, dy]):
            raise TypeError("dx och dy ska vara siffror")
        self.dx += dx
        self.dy += dy

    # Kontrollerar ifall att det är en kvadrat
    def is_square(self) -> bool:
        return self.width == self.height
    
    """ Jämförelse operatorer"""

    # Jämför rektanglars area, men även en rektangel och en cirkels area
    def __eq__(self, other) -> bool:
        if hasattr(other, "area"):
            return self.area == other.area
        return False
    
    #
    def __gt__(self, other) -> bool:
        if hasattr(other, "area"):
            return self.area > other.area
        return NotImplemented
    
    def __lt__(self, other) -> bool:
        if hasattr(other, "area"):
            return self.area < other.area
        return NotImplemented
    
    def __ge__(self, other) -> bool:
        if hasattr(other, "area"):
            return self.area >= other.area
        return NotImplemented
    
    def __le__(self, other) -> bool:
        if hasattr(other, "area"):
            return self.area <= other.area
        return NotImplemented
        