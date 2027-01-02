from orbitlab.physics import au_to_m, days_to_seconds, gravitational_force, gravitational_acceleration
from orbitlab.bodies import CelestialBody
from orbitlab.constants import SOLAR_MASS

def main():
    print("Welcome to OrbitLab!")

    distance = au_to_m(1)
    duration = days_to_seconds(2)

    print(f"1 AU = {distance} m")
    print(f"2 days = {duration} s")
    
    sun = CelestialBody("Sun", SOLAR_MASS, 0, 0, 0, 0)
    earth = CelestialBody("Earth", 5.9722e24, au_to_m(1), 0, 0, 29780)

    bodies = [sun, earth]

    for body in bodies:
        print(f"name : {body.name}")
        print(f"mass : {body.mass} kg")
        print(f"position : ({body.x},{body.y}) m")
        print(f"velocity : ({body.vx},{body.vy}) m/s")
    
    force = gravitational_force(sun,earth)
    print(f"Sun-Earth force : {force:.4e} N")

    ax_earth, ay_earth = gravitational_acceleration(earth,sun)
    print(f"Earth acceleration : ({ax_earth:.4e},{ay_earth:.4e}) m/s²")



 
if __name__ == "__main__":
    main()
