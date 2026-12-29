from orbitlab.physics import au_to_m, days_to_seconds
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
    
    print("earth :")
    print(f"name : {earth.name}")
    print(f"mass : {earth.mass} kg")
    print(f"position : ({earth.x},{earth.y}) m")
    print(f"velocity : ({earth.vx},{earth.vy}) m/s")

    print("sun :")
    print(f"name : {sun.name}")
    print(f"mass : {sun.mass} kg")
    print(f"position : ({sun.x},{sun.y}) m")
    print(f"velocity : ({sun.vx},{sun.vy}) m/s") 

 
if __name__ == "__main__":
    main()
