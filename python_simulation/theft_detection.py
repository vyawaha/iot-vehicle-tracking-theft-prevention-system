class TheftDetection:
    def __init__(self, speed_threshold=5):
        self.speed_threshold = speed_threshold

    def detect(
        self,
        expected_state,
        current_speed,
        inside_geofence
    ):
        alerts = []

        if (
            expected_state == "PARKED"
            and current_speed > self.speed_threshold
        ):
            alerts.append(
                "UNAUTHORIZED MOVEMENT DETECTED"
            )

        if not inside_geofence:
            alerts.append(
                "GEOFENCE VIOLATION"
            )

        if alerts:
            return True, alerts

        return False, []