class ComplexNumber:

    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        """Return the sum of two complex numbers."""
        return ComplexNumber(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        """Return the difference of two complex numbers."""
        return ComplexNumber(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other):
        """Return the product of two complex numbers."""
        real_part = self.real * other.real - self.imag * other.imag
        imag_part = self.real * other.imag + self.imag * other.real
        return ComplexNumber(real_part, imag_part)

    def conjugate(self):
        """Return the complex conjugate a - bi."""
        return ComplexNumber(self.real, -self.imag)

    def __truediv__(self, other):
        """Divide by another complex number, or return None if divisor is zero."""
        denominator = other.real ** 2 + other.imag ** 2
        if denominator == 0:
            return None

        numerator = self * other.conjugate()
        return ComplexNumber(
            numerator.real / denominator,
            numerator.imag / denominator
        )

    def __str__(self):
        """Return a readable string such as '3 - 2i'."""
        if self.imag == 0:
            return str(self.real)

        if self.real == 0:
            if self.imag == 1:
                return "i"
            if self.imag == -1:
                return "-i"
            return f"{self.imag}i"

        if self.imag < 0:
            imag_text = "- i" if self.imag == -1 else f"- {abs(self.imag)}i"
        else:
            imag_text = "+ i" if self.imag == 1 else f"+ {self.imag}i"

        return f"{self.real} {imag_text}"
