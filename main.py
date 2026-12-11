
# main.py
# Energy-Aware Multi-UAV Delivery Scheduling System
# Basic Integrated Version 1.0

from uav import UAV

from package import (
    create_sample_packages,
    display_payload_report,
    check_payload,
    deliver_package
)

from environment import plot_environment, BASE_POSITION


def run_simulation():

    print("\n" + "=" * 50)
    print("     MULTI-UAV DELIVERY SIMULATION SYSTEM")
    print("=" * 50)

    # STEP 1: Create UAV
    uav = UAV(
        uav_id="UAV-01",
        position=BASE_POSITION,
        max_payload=5.0,
        battery=80,
        speed=40
    )

    # STEP 2: Create delivery packages
    packages = create_sample_packages()

    # STEP 3: Display UAV information
    uav.display_info()

    # STEP 4: Display package feasibility report
    display_payload_report(
        packages,
        uav.max_payload
    )

    total_distance = 0
    successful_deliveries = 0
    rejected_deliveries = 0

    # STEP 5: Begin delivery operations
    print("\n" + "=" * 50)
    print("          DELIVERY OPERATIONS")
    print("=" * 50)

    for package in packages:

        print("\nProcessing Package:", package.package_id)

        # STEP 6: Check payload feasibility
        if not check_payload(package, uav):

            print(
                "Delivery rejected:",
                package.package_id,
                "exceeds UAV payload capacity."
            )

            rejected_deliveries += 1
            continue

        # STEP 7: Generate delivery route
        route = uav.generate_route(
            package.destination,
            BASE_POSITION
        )

        # STEP 8: Visualize delivery environment
        plot_environment(
            uav,
            packages,
            route,
            base=BASE_POSITION
        )

        # STEP 9: Move UAV to package destination
        outbound_distance = uav.move_to(
            package.destination
        )

        total_distance += outbound_distance

        # STEP 10: Mark package as delivered
        if deliver_package(package, uav):

            successful_deliveries += 1

        # STEP 11: Return UAV to base
        return_distance = uav.move_to(
            BASE_POSITION
        )

        total_distance += return_distance

        print("UAV returned safely to base.")

    # STEP 12: Generate final simulation report
    print("\n" + "=" * 50)
    print("          FINAL SIMULATION REPORT")
    print("=" * 50)

    print("UAV ID:", uav.uav_id)

    print("Total Distance Travelled:",
          round(total_distance, 2),
          "map units")

    print("Successful Deliveries:", successful_deliveries)

    print("Rejected Packages:", rejected_deliveries)

    print("Final UAV Position:", uav.position)

    print("\n----- FINAL PACKAGE STATUS -----")

    for package in packages:

        print(
            package.package_id,
            ":",
            package.status
        )

    print("\nSimulation Completed Successfully!")

    print("=" * 50)


# Program execution starts here
if __name__ == "__main__":

    run_simulation()
