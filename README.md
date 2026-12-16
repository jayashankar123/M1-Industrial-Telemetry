# M1 – Industrial Machine Telemetry Generation

## 1. Project Overview

This project generates simulated industrial machine telemetry using the AI4I 2020 Predictive Maintenance Dataset.

The objective is to generate structured JSON telemetry messages for three simulated machines and provide the output for integration with the M3 communication module.

## 2. Machine Configuration

| Machine ID | Number of Records |
|---|---:|
| MOTOR_01 | 3,334 |
| PUMP_01 | 3,333 |
| CONVEYOR_01 | 3,333 |
| **Total** | **10,000** |

## 3. Dataset

Source: AI4I 2020 Predictive Maintenance Dataset.

Measurements:
- Air temperature (°C)
- Process temperature (°C)
- Rotational speed (RPM)
- Torque (Nm)
- Tool wear (minutes)

Temperatures are converted from Kelvin to Celsius.

## 4. Telemetry Message Structure

Each telemetry message includes:

- schema_version
- message_id
- machine_id
- sequence_number
- timestamp_utc
- message_type
- machine_type
- measurements
- machine_failure

## 5. Project Files

| File | Description |
|---|---|
| ai4i2020.csv | Original dataset |
| telemetry_schema.py | Telemetry schema |
| telemetry_generator.py | Basic telemetry generation |
| multi_machine_generator.py | Multi-machine generation |
| multi_machine_telemetry.jsonl | 10,000 telemetry records |
| scenario_generator.py | Scenario generation |
| scenario_telemetry.jsonl | Scenario test records |
| validate_telemetry.py | Validation program |

## 6. Operating Scenarios

Three simulated operating scenarios have been generated:

- Normal: 10 records
- Warning: 10 records
- Abnormal: 10 records

Total scenario test records: 30.

The scenario measurements are simulated test values and are not certified industrial alarm thresholds.

## 7. Validation Results

| Validation | Result |
|---|---|
| Total telemetry records | 10,000 |
| Unique message IDs | 10,000 |
| Machine distribution | Passed |
| Required JSON fields | Passed |
| Measurement fields | Passed |
| Sequence numbers | Passed |
| UTC timestamps | Passed |
| Scenario labels | Verified |

## 8. How to Run

Install dependencies:

```bash
pip install pandas numpy
```

Generate telemetry:

```bash
python multi_machine_generator.py
```

Validate telemetry:

```bash
python validate_telemetry.py
```

Generate scenarios:

```bash
python scenario_generator.py
```

## 9. M3 Integration

The M3 team can use `multi_machine_telemetry.jsonl` as the telemetry input source.

Each line contains one independent JSON telemetry message.

Recommended integration workflow:

1. Read JSONL records line by line.
2. Parse each JSON message.
3. Identify the machine using machine_id.
4. Check message_id and sequence_number.
5. Process timestamp_utc.
6. Forward telemetry through the communication layer.

## 10. Project Status

M1 telemetry generation and the currently implemented validation checks are complete.

Further integration testing with M3 is required.

**Repository:** https://github.com/jayashankar123/M1-Industrial-Telemetry
