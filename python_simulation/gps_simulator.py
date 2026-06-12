import random
from datetime import datetime


class GPSSimulator:
    """
    Simulates realistic GPS behavior for an IoT vehicle
    tracking and theft prevention system.
    """

    def __init__(
        self,
        start_lat=19.076090,
        start_lon=72.877426,
        step_size=0.0005
    ):
        self.home_lat = start_lat
        self.home_lon = start_lon

        self.latitude = start_lat
        self.longitude = start_lon

        self.step_size = step_size

    def _create_response(self, speed):
        """
        Standard GPS response format.
        """

        return {
            "timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "latitude": round(
                self.latitude,
                6
            ),
            "longitude": round(
                self.longitude,
                6
            ),
            "speed": round(
                speed,
                2
            )
        }

    def generate_coordinate(self):
        """
        Simulate normal vehicle movement.
        """

        lat_change = random.uniform(
            -self.step_size,
            self.step_size
        )

        lon_change = random.uniform(
            -self.step_size,
            self.step_size
        )

        self.latitude += lat_change
        self.longitude += lon_change

        speed = random.uniform(
            20,
            80
        )

        return self._create_response(
            speed
        )

    def simulate_parked_vehicle(self):
        """
        Simulate parked condition.
        """

        return self._create_response(
            0.0
        )

    def simulate_unauthorized_movement(self):
        """
        Vehicle should be parked,
        but suddenly moves.
        """

        self.latitude += random.uniform(
            0.0005,
            0.0015
        )

        self.longitude += random.uniform(
            0.0005,
            0.0015
        )

        speed = random.uniform(
            20,
            60
        )

        return self._create_response(
            speed
        )

    def simulate_geofence_escape(self):
        """
        Simulate sudden movement outside
        the safe zone.
        """

        self.latitude += random.uniform(
            0.005,
            0.008
        )

        self.longitude += random.uniform(
            0.005,
            0.008
        )

        speed = random.uniform(
            60,
            100
        )

        return self._create_response(
            speed
        )

    def get_current_location(self):
        """
        Return current position.
        """

        return self._create_response(
            0.0
        )

    def reset_to_home(self):
        """
        Reset vehicle back to
        the safe zone.
        """

        self.latitude = self.home_lat
        self.longitude = self.home_lon