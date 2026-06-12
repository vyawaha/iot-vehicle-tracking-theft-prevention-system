import random


class VehicleEngine:
    """
    Controls the expected state of the vehicle.

    NORMAL:
        Vehicle is expected to be moving normally.

    PARKED:
        Vehicle is expected to remain stationary.

    Actual theft is determined by the
    TheftDetection engine and NOT generated here.
    """

    NORMAL = "NORMAL"
    PARKED = "PARKED"

    def __init__(self):
        self.state = self.NORMAL

    def set_state(self, state):
        """
        Manually set vehicle state.
        """

        valid_states = [
            self.NORMAL,
            self.PARKED
        ]

        if state not in valid_states:
            raise ValueError(
                f"Invalid state: {state}"
            )

        self.state = state

    def get_state(self):
        """
        Return current expected state.
        """

        return self.state

    def random_state(self):
        """
        Simulate realistic vehicle behavior.

        Higher probability of normal driving,
        lower probability of parking.
        """

        self.state = random.choice([
            self.NORMAL,
            self.NORMAL,
            self.NORMAL,
            self.NORMAL,
            self.PARKED
        ])

        return self.state

    def simulate_daily_pattern(self):
        """
        Simulate a more realistic usage pattern.

        Morning and evening:
            More movement.

        Occasional parking periods.
        """

        patterns = [
            self.NORMAL,
            self.NORMAL,
            self.NORMAL,
            self.NORMAL,
            self.NORMAL,
            self.PARKED,
            self.NORMAL,
            self.NORMAL,
            self.PARKED
        ]

        self.state = random.choice(patterns)

        return self.state