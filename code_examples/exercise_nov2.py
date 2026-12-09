import os
#print(os.getcwd())
#print(os.listdir())
os.mkdir("data")
with open("data/test.txt","w") as f:
    f.write("hello\n")
with open("data/test.txt","r") as f:
    print(f.readline())
