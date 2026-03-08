import os
import json
from datetime import datetime


def save_scan(vehicle, codes, diagnosis):

    if not os.path.exists("scans"):
        os.makedirs("scans")

    now = datetime.now()

    timestamp = now.strftime("%Y-%m-%d_%H-%M-%S")

    vehicle_name = vehicle.replace(" ", "_")

    codes_file = f"scans/{timestamp}_{vehicle_name}_codes.json"
    diagnosis_file = f"scans/{timestamp}_{vehicle_name}_diagnosis.txt"

    codes_data = {
        "vehicle": vehicle,
        "timestamp": timestamp,
        "codes": codes
    }

    with open(codes_file, "w", encoding="utf-8") as f:
        json.dump(codes_data, f, indent=4)

    with open(diagnosis_file, "w", encoding="utf-8") as f:
        f.write(diagnosis)

    return codes_file, diagnosis_file