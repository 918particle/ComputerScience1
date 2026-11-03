from complex_number import ComplexNumber

points = [
    [a, b]
    for a in range(-3, 4)
    for b in range(-3, 4)
]

print("Number of points:", len(points))


complex_grid = {
    i: {
        "real": points[i][0],
        "imag": points[i][1]
    }
    for i in range(len(points))
}


print("Key 10 real:", complex_grid[10]["real"])
print("Key 10 imag:", complex_grid[10]["imag"])


for i in complex_grid:
    print(
        "ID:", i,
        "z =", complex_grid[i]["real"],
        "+", str(complex_grid[i]["imag"]) + "i"
    )

print("")
print("Finding Poles")


candidates = [
    ComplexNumber(a, b)
    for a in range(-3, 4)
    for b in range(-3, 4)
]

def denominator(z):
    two = ComplexNumber(2, 0)
    five = ComplexNumber(5, 0)

    return z * z + two * z + five


poles = []

for z in candidates:
    value = denominator(z)

    if value.real == 0 and value.imag == 0:
        poles.append(z)


print("Poles:")

for pole in poles:
    print(pole)


pole_dictionary = {
    i + 1: {
        "real": poles[i].real,
        "imag": poles[i].imag
    }
    for i in range(len(poles))
}


print("Pole Dictionary:")
print(pole_dictionary)