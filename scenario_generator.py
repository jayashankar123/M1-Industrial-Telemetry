
import json
import uuid
import random
from datetime import datetime, timezone

# Generate machine telemetry for different scenarios
def generate_scenario(scenario, sequence):

    if scenario == "normal":
        air_temp = round(random.uniform(24, 28), 2)
        process_temp = round(random.uniform(34, 38), 2)
        speed = random.randint(1400, 1600)
        torque = round(random.uniform(35, 45), 2)

    elif scenario == "warning":
        air_temp = round(random.uniform(30, 35), 2)
        process_temp = round(random.uniform(40, 48), 2)
        speed = random.randint(1300, 1700)
        torque = round(random.uniform(45, 55), 2)

    elif scenario == "abnormal":
        air_temp = round(random.uniform(38, 45), 2)
        process_temp = round(random.uniform(50, 60), 2)
        speed = random.randint(1800, 2200)
        torque = round(random.uniform(55, 70), 2)

    else:
        raise ValueError("Invalid scenario")

    telemetry = {
        "schema_version": "1.0",
        "message_id": "MSG-" + str(uuid.uuid4()),
        "machine_id": "MOTOR_01",
        "sequence_number": sequence,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "message_type": "machine_telemetry",
        "scenario": scenario,
        "measurements": {
            "air_temperature_c": air_temp,
            "process_temperature_c": process_temp,
            "rotational_speed_rpm": speed,
            "torque_nm": torque,
            "tool_wear_min": random.randint(0, 250)
        }
    }

    return telemetry


# Generate 10 records for each scenario
scenarios = ["normal", "warning", "abnormal"]

with open("scenario_telemetry.jsonl", "w") as file:

    sequence = 1

    for scenario in scenarios:

        for i in range(10):

            data = generate_scenario(scenario, sequence)

            file.write(json.dumps(data) + "\n")

            print(scenario.upper(), data["measurements"])

            sequence += 1

print("\nScenario generation completed!")
print("Total records generated: 30")
