from particle2d import Particle2D


p1 = Particle2D(1, 2, 3, -1)
p2 = Particle2D(-2, 0, 1, 2)


print("p1 initial position:", (p1.x, p1.y))
print("p1 speed:", p1.speed())
print("p1 distance:", p1.distance())

p1.update(0.5)

print("p1 new position:", (p1.x, p1.y))
print("p1 new distance:", p1.distance())


print("")


print("p2 initial position:", (p2.x, p2.y))
print("p2 speed:", p2.speed())
print("p2 distance:", p2.distance())

p2.update(0.5)

print("p2 new position:", (p2.x, p2.y))
print("p2 new distance:", p2.distance())