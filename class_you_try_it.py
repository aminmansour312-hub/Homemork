
class Coordinate:
    def __init__(self, center, radius):
        if not isinstance(center, Coordinate):
            raise ValueError("center must be a Coordinate object")

        if not isinstance(radius, int):
            raise ValueError("radius must be an int")

        self.center = center
        self.radius = radius

