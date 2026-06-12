import math


class Geofence:
    def __init__(self, center_lat, center_lon, radius_meters=500):
        self.center_lat = center_lat
        self.center_lon = center_lon
        self.radius_meters = radius_meters

    def calculate_distance(self, lat, lon):
        """
        Haversine formula to calculate distance in meters.
        """

        R = 6371000

        lat1 = math.radians(self.center_lat)
        lon1 = math.radians(self.center_lon)

        lat2 = math.radians(lat)
        lon2 = math.radians(lon)

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = (
            math.sin(dlat / 2) ** 2
            + math.cos(lat1)
            * math.cos(lat2)
            * math.sin(dlon / 2) ** 2
        )

        c = 2 * math.atan2(
            math.sqrt(a),
            math.sqrt(1 - a)
        )

        return R * c

    def is_inside(self, lat, lon):
        distance = self.calculate_distance(lat, lon)

        return distance <= self.radius_meters