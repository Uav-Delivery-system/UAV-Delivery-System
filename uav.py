
# uav.py
# UAV Class and Movement Management

import math


class UAV:

    def __init__(self, uav_id, position, max_payload, battery, speed):

        self.uav_id = uav_id
        self.position = position
        self.max_payload = max_payload
        self.battery = battery
        self.speed = speed

    # Display UAV information
    def display_info(self):

        print("\n----- UAV INFORMATION -----")
        print("UAV ID:", self.uav_id)
        print("Current Position:", self.position)
        print("Maximum Payload:", self.max_payload, "kg")
        print("Battery Level:", self.battery, "%")
        print("Flight Speed:", self.speed, "km/h")

    # Calculate distance between two positions
    def calculate_distance(self, destination):

        return math.dist(self.position, destination)

    # Move UAV to destination
    def move_to(self, destination):

        distance = self.calculate_distance(destination)

        print("\nUAV is moving...")
        print("Starting Position:", self.position)
        print("Destination:", destination)
        print("Distance Travelled:", round(distance, 2), "map units")

        self.position = destination

        print("UAV reached:", self.position)

        return distance

    # Calculate estimated travel time
    def calculate_time(self, distance, scale=None):

        if scale is None:
            print("Real travel time cannot be calculated without map scale.")
            return None

        if self.speed <= 0:
            raise ValueError("UAV speed must be greater than zero.")

        distance_km = distance * scale
        time_hours = distance_km / self.speed

        return time_hours

    # Generate delivery and return route
    def generate_route(self, destination, base=None):

        if base is None:
            base = self.position

        route = [self.position, destination, base]

        print("\n----- DELIVERY ROUTE -----")
        print("Base:", base)
        print("Package Destination:", destination)
        print("Return to Base:", base)

        return route
