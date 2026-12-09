# COSC 120
# Problem Set 8
# Pete Garcia


# -------------------------
# 1. INHERITANCE BASICS
# -------------------------

class Employee:

    def print_company(self):
        print("Whittier College")


class Developer(Employee):

    def update_codebase(self):
        print("Code updated")


developer = Developer()

developer.print_company()
developer.update_codebase()


# -------------------------
# 2. OVERRIDING A METHOD
# -------------------------

class Shape:

    def describe(self):
        return "shape"


class Rectangle(Shape):

    def describe(self):
        return "rectangle"


r = Rectangle()

print(r.describe())


# -------------------------
# 3. READING AND WRITING FILES
# -------------------------

# Read the first line of notes.txt

try:

    with open("notes.txt", "r") as f:

        line = f.readline()

        print(line)

except FileNotFoundError:

    print("notes.txt was not found")


# Add Done! to the end of notes.txt

with open("notes.txt", "a") as f:

    f.write("Done!\n")


# -------------------------
# 4. EXCEPTIONS
# -------------------------

name = input("Enter a filename: ")

try:

    f = open(name)

    lines = f.readlines()

    print(len(lines))

    f.close()

except FileNotFoundError:

    print("File not found:", name)


# Integer exception example

text = input("Enter an integer: ")

try:

    n = int(text)

except ValueError:

    print("Not an integer")

else:

    print("n =", n)

finally:

    print("Finished")


# -------------------------
# 5. RAISING AN EXCEPTION
# -------------------------

class Order:

    def __init__(self, quantity):

        if quantity < 0:

            raise ValueError(
                "quantity must be nonnegative"
            )

        self.quantity = quantity


order1 = Order(5)

print("Order quantity:", order1.quantity)