from orbitlab.constants import AU
from orbitlab.constants import DAY

def au_to_m (distance_au):
    resultat = AU*distance_au
    return resultat

def days_to_seconds(days):
    resultat = DAY*days
    return resultat
