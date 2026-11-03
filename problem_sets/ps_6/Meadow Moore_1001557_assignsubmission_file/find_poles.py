from complex_number import ComplexNumber


def denominator(z):
    two = ComplexNumber(2, 0)
    five = ComplexNumber(5, 0)
    return z * z + two * z + five

def main():
    points = [
        [a, b]
        for a in range(-3, 4)
        for b in range(-3, 4)
    ]
    print(f"Number of points: {len(points)}")  # 49

    complex_grid = {
        i: {
            "real": points[i][0],
            "imag": points[i][1]
        }
        for i in range(len(points))
    }

    print("Entry with key 10:")
    print("real:", complex_grid[10]["real"])
    print("imag:", complex_grid[10]["imag"])

    print("\nAll grid entries:")
    for point_id, parts in complex_grid.items():
        z = ComplexNumber(parts["real"], parts["imag"])
        print(f"ID: {point_id}   z = {z}")

    candidates = [
        ComplexNumber(a, b)
        for a in range(-3, 4)
        for b in range(-3, 4)
    ]

    poles = []
    for z in candidates:
        value = denominator(z)
        if value.real == 0 and value.imag == 0:
            poles.append(z)

    print("\nPoles found:")
    for pole in poles:
        print(pole)

    pole_data = {
        i + 1: {"real": pole.real, "imag": pole.imag}
        for i, pole in enumerate(poles)
    }
    print("\nPole dictionary:")
    print(pole_data)


if __name__ == "__main__":
    main()