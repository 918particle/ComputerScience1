def all_positive(values):
    # Base case: no values remain
    if len(values)==0:
        return True
    x = values.pop()
    if x<0:
        return False
    return all_positive(values)
values = [7, 12, 4, 19, 3, 8, 15, 2, 11, 6, 14, 5,-0.000001]
print(all_positive(values))

def factorial(n):
    if(n < 0):
        print("error: integer less than 1")
        return -1
    if n==0 or n==1:
        return 1
    return n*factorial(n-1)

print(factorial(-1))
