
import pandas as pd
import json
import uuid
import random
from datetime import datetime, timezone
from pathlib import Path

# =====================================
# CONFIGURATION
# =====================================

DATASET_FILE = "ai4i2020.csv"
OUTPUT_FILE = "multi_machine_telemetry.jsonl"

MACHINES = [
    "MOTOR_01",
    "PUMP_01",
    "CONVEYOR_01"
]

TOTAL_RECORDS = 10000

# =====================================
# LOAD DATASET
# =====================================

print("Loading AI4I dataset...")

df = pd.read_csv(DATASET_FILE)

print("Dataset loaded:", len(df), "records")

# =====================================
# MACHINE DISTRIBUTION
# =====================================

machine_counts = {
    "MOTOR_01": 3334,
    "PUMP_01": 3333,
    "CONVEYOR_01": 3333
}

# =====================================
# GENERATE TELEMETRY
# =====================================

sequence_numbers = {machine: 0 for machine in MACHINES}

telemetry_records = []

for machine, count in machine_counts.items():

    for i in range(count):

        # Select dataset row
        row = df.iloc[(len(telemetry_records)) % len(df)]

        # Increment sequence number
        sequence_numbers[machine] += 1

        # Convert temperature from Kelvin to Celsius
        air_temp = round(
            row["Air temperature [K]"] - 273.15, 2
        )

        process_temp = round(
            row["Process temperature [K]"] - 273.15, 2
        )

        # Create telemetry message
        telemetry = {

            "schema_version": "1.0",

            "message_id": "MSG-" + str(uuid.uuid4()),

            "machine_id": machine,

            "sequence_number": sequence_numbers[machine],

            "timestamp_utc": datetime.now(
                timezone.utc
            ).isoformat(),

            "message_type": "machine_telemetry",

            "machine_type": str(row["Type"]),

            "measurements": {

                "air_temperature_c": air_temp,

                "process_temperature_c": process_temp,

                "rotational_speed_rpm": int(
                    row["Rotational speed [rpm]"]
                ),

                "torque_nm": float(
                    row["Torque [Nm]"]
                ),

                "tool_wear_min": int(
                    row["Tool wear [min]"]
                )
            },

            "machine_failure": int(
                row["Machine failure"]
            )
        }

        telemetry_records.append(telemetry)

# =====================================
# SHUFFLE RECORDS
# =====================================

random.shuffle(telemetry_records)

# =====================================
# SAVE JSONL FILE
# =====================================

with open(OUTPUT_FILE, "w") as file:

    for record in telemetry_records:

        file.write(
            json.dumps(record) + "\n"
        )

# =====================================
# FINAL SUMMARY
# =====================================

print("\nTELEMETRY GENERATION COMPLETE")

print("Total records:", len(telemetry_records))

print("\nMachine distribution:")

for machine, count in machine_counts.items():

    print(machine, ":", count)

print("\nOutput file:", OUTPUT_FILE)

print("File generated successfully!")
