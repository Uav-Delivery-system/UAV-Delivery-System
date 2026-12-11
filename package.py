
# package.py
# Member 4: Package Class and Payload Feasibility


class Package:

    def __init__(self, package_id, weight, destination, priority):

        self.package_id = package_id
        self.weight = weight
        self.destination = destination
        self.priority = priority
        self.status = "Pending"

    # Display package information
    def display_details(self):

        print("\n----- PACKAGE INFORMATION -----")
        print("Package ID:", self.package_id)
        print("Weight:", self.weight, "kg")
        print("Destination:", self.destination)
        print("Priority:", self.priority)
        print("Status:", self.status)

    # Update delivery status
    def mark_delivered(self):

        self.status = "Delivered"


# Check whether package weight is within UAV payload capacity
def check_payload(package, uav):

    return package.weight <= uav.max_payload


# Create sample packages
def create_sample_packages():

    return [

        Package("P1", 1.5, (30, 40), "High"),

        Package("P2", 2.0, (60, 20), "Normal"),

        Package("P3", 6.0, (20, 70), "Emergency")

    ]


# Display payload feasibility report
def display_payload_report(packages, max_payload):

    print("\n" + "=" * 45)
    print("       UAV PACKAGE FEASIBILITY REPORT")
    print("=" * 45)

    print("UAV Maximum Payload:", max_payload, "kg")

    for package in packages:

        package.display_details()

        if package.weight <= max_payload:

            print("Payload Check: PASS")
            print("Delivery Eligibility: Eligible")

        else:

            print("Payload Check: FAIL")
            print("Delivery Eligibility: Not Eligible")

        print("-" * 45)


# Deliver package if payload check passes
def deliver_package(package, uav):

    if not check_payload(package, uav):

        print(
            "Delivery rejected:",
            package.package_id,
            "exceeds UAV payload limit."
        )

        return False

    package.mark_delivered()

    print(package.package_id, "delivered successfully!")

    return True
