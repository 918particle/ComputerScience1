def all_nonnegative(values):

    if len(values) == 0:
        return True

    value = values.pop()

    if value < 0:
        return False

    return all_nonnegative(values)


def factorial(n):

    if n < 0:
        return None

    if n == 0:
        return 1

    return n * factorial(n - 1)


def binary_search(values, target, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if values[mid] == target:
        return mid

    elif target < values[mid]:
        return binary_search(values, target, low, mid - 1)

    else:
        return binary_search(values, target, mid + 1, high)


# Section 2:

a = [4, 9, 0, 12, 3, 7]
b = [4, 9, -2, 12, 3, 7]

print("List a:", all_nonnegative(a))
print("List b:", all_nonnegative(b))


print("factorial(7):", factorial(7))
print("factorial(-3):", factorial(-3))


values = [
    2, 6, 9, 13, 18,
    21, 27, 31, 36, 42,
    48, 55, 63, 72, 84
]

print(
    "Search 63:",
    binary_search(values, 63, 0, len(values) - 1)
)

print(
    "Search 50:",
    binary_search(values, 50, 0, len(values) - 1)
)