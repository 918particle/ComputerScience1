class Particle2D:
    def __init__(self,x,y,vx,vy):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy

        def update(self, dt):
            self.x += self.vx * dt
            self.y += self.vy * dt
            
            def speed (self):
                return (self.vx**2 + self.vy**2)**0.5

def distance(self):
        return (self.x**2 + self.y**2)**0.5