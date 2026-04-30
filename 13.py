# Program: Describe a trip

def describe_trip(*cities, **details):
    if not cities:
        print("No cities provided")
        return

    print("Cities visited:", ", ".join(cities))

    for key, value in details.items():
        print(f"{key}: {value}")

describe_trip("Paris", "London", duration="2 weeks", budget="2000 USD")
describe_trip()