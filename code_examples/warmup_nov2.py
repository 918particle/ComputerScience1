samples = []
with open("samples.txt", "r") as file:
    for line in file:
        parts = line.strip().split(",")
        sample = {"id": int(parts[0]),"chemical": parts[1],"concentration": float(parts[2]),"mass": float(parts[3])}
        samples.append(sample)

def find_chemical(samples, name):
    for sample in samples:
        if name.lower() in sample["chemical"].lower():
            print(sample)

find_chemical(samples,"glu")
