from math import sqrt


class CelestialBody:
    def __init__(self, name, mass, x, y, vx, vy):
        if mass <= 0:
            raise ValueError(f"mass must be > 0, got {mass} kg")

        self.name = name
        self.mass = mass
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy

    def speed(self):
        return sqrt(self.vx*self.vx+self.vy*self.vy)

    def distance_to(self, other):
        return sqrt((other.x-self.x)**2 + (other.y-self.y)**2)

    def __repr__(self):
        return f"CelestialBody(name={self.name}, mass={self.mass} kg)"


