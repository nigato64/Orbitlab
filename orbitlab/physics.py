from orbitlab.constants import AU
from orbitlab.constants import DAY
from orbitlab.constants import G
from orbitlab.bodies import CelestialBody

#fonction permettant de convertir des AU en m
def au_to_m (distance_au):    
    resultat = AU*distance_au
    return resultat

#fonction permettant de convertir des jours en secondes
def days_to_seconds(days):
    resultat = DAY*days
    return resultat

#fonction permettant de calculer la force gravitationnelle (en N) entre deux corps
def gravitational_force(body, other):
    distance = body.distance_to(other)
    if distance == 0:
        raise ValueError(f"distance must be > 0, {body.name} and {other.name} are at the same position")
    resultat = G*(body.mass*other.mass)/(distance)**2
    return resultat

def gravitational_force_vector(body, other):
    dx = other.x-body.x
    dy = other.y-body.y
    distance = body.distance_to(other)

    fx = gravitational_force(body,other)*dx/distance
    fy = gravitational_force(body,other)*dy/distance

    return (fx,fy)

def gravitational_acceleration(body, other):
    (fx,fy) = gravitational_force_vector(body,other)
    return (fx/body.mass,fy/other.mass)





