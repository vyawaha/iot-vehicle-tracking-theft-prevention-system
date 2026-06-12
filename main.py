import random
import time

from python_simulation.gps_simulator import GPSSimulator
from python_simulation.vehicle_engine import VehicleEngine
from python_simulation.geofence import Geofence
from python_simulation.theft_detection import TheftDetection
from python_simulation.alert_system import AlertSystem


def generate_google_maps_url(lat, lon):
    return f"https://www.google.com/maps?q={lat},{lon}"


def display_data(
    cycle,
    total_cycles,
    data,
    expected_state,
    actual_status,
    alerts,
    inside_geofence
):
    maps_url = generate_google_maps_url(
        data["latitude"],
        data["longitude"]
    )

    print(f"\nSimulation Cycle: {cycle}/{total_cycles}")

    print("\n" + "=" * 70)

    print(f"Timestamp       : {data['timestamp']}")
    print(f"Latitude        : {data['latitude']}")
    print(f"Longitude       : {data['longitude']}")
    print(f"Speed           : {data['speed']} km/h")
    print(f"Expected State  : {expected_state}")
    print(f"Actual Status   : {actual_status}")
    print(
        f"Inside Geofence : {'YES' if inside_geofence else 'NO'}"
    )

    if alerts:
        print(f"Alerts          : {', '.join(alerts)}")
    else:
        print("Alerts          : None")

    print(f"Google Maps     : {maps_url}")

    print("=" * 70)


def main():
    print("\nIoT Vehicle Tracking & Theft Prevention System")
    print("Advanced Rule-Based Simulation Started...")

    gps = GPSSimulator()

    vehicle = VehicleEngine()

    geofence = Geofence(
        center_lat=19.076090,
        center_lon=72.877426,
        radius_meters=1500
    )

    detector = TheftDetection(
        speed_threshold=5
    )

    logger = AlertSystem()

    TOTAL_CYCLES = 20

    for cycle in range(1, TOTAL_CYCLES + 1):

        expected_state = vehicle.random_state()

        if expected_state == VehicleEngine.NORMAL:

            event = random.random()

            # 10% chance of geofence escape
            if event < 0.10:
                data = gps.simulate_geofence_escape()
            else:
                data = gps.generate_coordinate()

        else:
            event = random.random()

            # 20% chance of theft while parked
            if event < 0.20:
                data = gps.simulate_unauthorized_movement()
            else:
                data = gps.simulate_parked_vehicle()

        inside_geofence = geofence.is_inside(
            data["latitude"],
            data["longitude"]
        )

        theft_detected, alerts = detector.detect(
            expected_state,
            data["speed"],
            inside_geofence
        )

        if theft_detected:
            actual_status = "STOLEN"
        else:
            actual_status = expected_state

        maps_url = generate_google_maps_url(
            data["latitude"],
            data["longitude"]
        )

        logger.log(
            data,
            actual_status,
            alerts,
            maps_url
        )

        display_data(
            cycle,
            TOTAL_CYCLES,
            data,
            expected_state,
            actual_status,
            alerts,
            inside_geofence
        )

        if actual_status == "STOLEN":
            print("\n⚠ Theft event handled.")
            print("Vehicle returned to safe zone.\n")

            gps.reset_to_home()

        time.sleep(2)

    print("\nSimulation Completed Successfully.")
    print("Vehicle logs saved to:")
    print("data/vehicle_logs.csv")


if __name__ == "__main__":
    main()