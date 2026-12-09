file_name = input("Enter file name: ")
try:
    with open(file_name, "r") as f:
        line = f.readline()
except FileNotFoundError:
    with open("samples.txt", "r") as f:
        line = f.readline()
else:
    print(line)
finally:
    print(line)
