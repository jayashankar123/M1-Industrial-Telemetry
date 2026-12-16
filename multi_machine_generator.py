
import pandas as pd
import json
import uuid
from datetime import datetime, timezone

# Load the existing dataset
df = pd.read_csv("ai4i2020.csv")

# Three simulated industrial machines
machines = ["MOTOR_01", "PUMP_01", "CONVEYOR_01"]

# Maintain a separate sequence number for each machine
sequence_numbers = {
    machine: 0 for machine in machines
}

output_file = "multi_machine_telemetry.jsonl"

with open(output_file, "w") as file:

    for index, row in df.iterrows():

        # Assign dataset rows to machines in rotation
        machine_id = machines[index % len(machines)]

        sequence_numbers[machine_id] += 1

        telemetry = {
            "message_id": str(uuid.uuid4()),
            "machine_id": machine_id,
            "sequence_number": sequence_numbers[machine_id],
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),

            "machine_type": row["Type"],

            "measurements": {
                "air_temperature_c": round(
                    row["Air temperature [K]"] - 273.15, 2
                ),
                "process_temperature_c": round(
                    row["Process temperature [K]"] - 273.15, 2
                ),
                "rotational_speed_rpm": int(
                    row["Rotational speed [rpm]"]
                ),
                "torque_nm": float(row["Torque [Nm]"]),
                "tool_wear_min": int(row["Tool wear [min]"])
            },

            "machine_failure": int(row["Machine failure"])
        }

        file.write(json.dumps(telemetry) + "\n")

print("Multi-machine telemetry generation completed!")
print("Total records:", len(df))
print("Output file:", output_file)

for machine, count in sequence_numbers.items():
    print(machine, "records:", count)
