class Circle():
    def __init__(self,radius):
        self.R = radius

    def get_radius(self):
        return self.R
    
    def set_radius(self, radius):
        self.R = radius

    def area(self):
        return 3.14*(self.R**2)
        
    def __eq__(self, other):
        return other.R == self.R
    
    def __gt__(self, other):
        return other.R if other.R > self.R else self.R
    
    def __add__(self, other):
        return Circle(self.R + other.R)
    
    def __str__(self):
    
        return f"radius is {self.R}"
    

    


