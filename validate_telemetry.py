
import json
from collections import Counter

filename = "multi_machine_telemetry.jsonl"

records = []

with open(filename, "r") as file:
    for line in file:
        records.append(json.loads(line))

print("TOTAL RECORDS:", len(records))

# Check machine distribution
machines = Counter(r["machine_id"] for r in records)
print("\nMACHINE DISTRIBUTION:")
print(dict(machines))

# Check unique message IDs
message_ids = [r["message_id"] for r in records]
print("\nUNIQUE MESSAGE IDs:", len(set(message_ids)))

# Check required fields
required = [
    "schema_version",
    "message_id",
    "machine_id",
    "sequence_number",
    "timestamp_utc",
    "message_type",
    "machine_type",
    "measurements"
]

valid = all(
    all(field in record for field in required)
    for record in records
)

print("\nREQUIRED FIELDS VALID:", valid)

# Check measurement fields
measurement_fields = [
    "air_temperature_c",
    "process_temperature_c",
    "rotational_speed_rpm",
    "torque_nm",
    "tool_wear_min"
]

measurement_valid = all(
    all(field in r["measurements"] for field in measurement_fields)
    for r in records
)

print("MEASUREMENTS VALID:", measurement_valid)

# Final result
print("\nVALIDATION COMPLETE")
