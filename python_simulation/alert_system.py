import csv
import os


class AlertSystem:
    def __init__(
        self,
        csv_path="data/vehicle_logs.csv"
    ):
        self.csv_path = csv_path

        os.makedirs(
            os.path.dirname(csv_path),
            exist_ok=True
        )

        if not os.path.exists(csv_path):
            with open(
                csv_path,
                "w",
                newline=""
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    "timestamp",
                    "latitude",
                    "longitude",
                    "speed",
                    "status",
                    "alerts",
                    "google_maps"
                ])

    def log(
        self,
        data,
        status,
        alerts,
        maps_url
    ):
        with open(
            self.csv_path,
            "a",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                data["timestamp"],
                data["latitude"],
                data["longitude"],
                data["speed"],
                status,
                "; ".join(alerts),
                maps_url
            ])