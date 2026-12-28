from orbitlab.physics import au_to_m, days_to_seconds


def main():
    print("Welcome to OrbitLab!")

    distance = au_to_m(1)
    duration = days_to_seconds(2)

    print(f"1 AU = {distance} m")
    print(f"2 days = {duration} s")


if __name__ == "__main__":
    main()
