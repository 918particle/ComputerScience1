import random
import math
import matplotlib.pyplot as plt
N0 = 1000
lam = 0.1
dt = 1.0
p = lam*dt
N = N0
times = [0]
counts = [N0]
for t in range(1,41):
    for i in range(N):
        if random.random() < p:
            N -= 1
    times.append(t)
    counts.append(N)
theory = []
for t in times:
    N_theory = N0 * math.exp(-lam*t)
    theory.append(N_theory)
plt.plot(times,counts,'o',label='simulation')
plt.plot(times,theory,label='theory')
plt.xlabel('Time')
plt.ylabel('Nuclei remaining')
plt.legend()
plt.show()
