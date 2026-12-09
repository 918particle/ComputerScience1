import random
N = 100000
inside = 0
for i in range(N):
    x = random.random()
    y = random.random()
    if x*x + y*y <= 1.0:
        inside += 1
pi_est = 4.0 * inside / N
print(pi_est)
