
import pandas as pd
import json
import uuid
from datetime import datetime, timezone

# Load dataset
df = pd.read_csv("ai4i2020.csv")

# Open output file
with open("telemetry.jsonl", "w") as file:

    # Process all dataset rows
    for index, row in df.iterrows():

        telemetry = {
            "schema_version": "1.0",
            "message_id": "MSG-" + str(uuid.uuid4()),
            "machine_id": "MOTOR_01",
            "sequence_number": index + 1,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "message_type": "machine_telemetry",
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

        # Write one JSON message per line
        file.write(json.dumps(telemetry) + "\n")

print("Telemetry generation completed!")
print("Total records generated:", len(df))
print("Output file: telemetry.jsonl")
