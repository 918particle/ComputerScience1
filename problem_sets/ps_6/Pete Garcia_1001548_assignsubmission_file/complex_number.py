class ComplexNumber:
    """Represents a complex number with real and imaginary parts."""

    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return ComplexNumber(
            self.real + other.real,
            self.imag + other.imag
        )

    def __sub__(self, other):
        return ComplexNumber(
            self.real - other.real,
            self.imag - other.imag
        )

    def __mul__(self, other):
        real = self.real * other.real - self.imag * other.imag
        imag = self.real * other.imag + self.imag * other.real

        return ComplexNumber(real, imag)

    def conjugate(self):
        return ComplexNumber(
            self.real,
            -self.imag
        )

    def __truediv__(self, other):
        den = other.real**2 + other.imag**2

        if den == 0:
            return None

        real = (
            self.real * other.real
            + self.imag * other.imag
        ) / den

        imag = (
            self.imag * other.real
            - self.real * other.imag
        ) / den

        return ComplexNumber(real, imag)

    def __str__(self):
        if self.imag >= 0:
            return str(self.real) + " + " + str(self.imag) + "i"
        else:
            return str(self.real) + " - " + str(abs(self.imag)) + "i"