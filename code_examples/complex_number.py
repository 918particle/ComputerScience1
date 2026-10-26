from vector2d import Vector2D
class ComplexNumber(Vector2D):
    def __init__(self,real,imag):
        super().__init__(real,imag)
    def __add__(self,other):
        return ComplexNumber(
            self.x+other.x,
            self.y+other.y)
    def __mul__(self,other):
        return ComplexNumber(
            real = self.x*other.x-self.y*other.y,
            imag = self.x*other.y+self.y*other.x)
    def real(self):
        return self.x
    def imag(self):
        return self.y

z1 = ComplexNumber(1,2)
z2 = ComplexNumber(2,1)
z3 = z1+z2
print(type(z3))
print(z3.real())
print(z3.imag())
