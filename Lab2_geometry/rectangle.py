class Rectangle:
    
    """En class som skapar en rektangel"""

    def __init__(self, x: float = 0, y: float = 0, width: float = 1, height: float = 1):
        
        if not all(isinstance(v, (int, float)) for v in[x, y, width, height]):
            raise TypeError("x, y, width och height måste vara siffor")
        if width <= 0 or height <= 0:
            raise ValueError("width och height ska vara mer än 0")
        
        self.x = x
        self.y = y
        self.width = width
        self.height = height

