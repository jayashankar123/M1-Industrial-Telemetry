# M1 – Industrial Telemetry Test Report

## 1. Project Information

**Project:** Industrial Machine Telemetry Generation  
**Module:** M1 – Data Generation  
**Dataset:** AI4I 2020 Predictive Maintenance Dataset  
**Status:** Core generation and validation checks passed

## 2. Telemetry Generation Results

Total telemetry records generated: **10,000**

| Machine ID | Records Generated |
|---|---:|
| MOTOR_01 | 3,334 |
| PUMP_01 | 3,333 |
| CONVEYOR_01 | 3,333 |
| **Total** | **10,000** |

## 3. Validation Test Results

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| JSON record count | 10,000 | 10,000 | PASS |
| Unique message IDs | 10,000 | 10,000 | PASS |
| Machine distribution | 3 machines | 3 machines | PASS |
| Required JSON fields | All present | All present | PASS |
| Measurement fields | All present | All present | PASS |
| Sequence numbers | Consecutive per machine | Consecutive | PASS |
| UTC timestamps | Valid UTC timestamps | 10,000 valid | PASS |

## 4. Sequence Number Verification

| Machine | First Sequence | Last Sequence | Result |
|---|---:|---:|---|
| MOTOR_01 | 1 | 3,334 | PASS |
| PUMP_01 | 1 | 3,333 | PASS |
| CONVEYOR_01 | 1 | 3,333 | PASS |

All machine sequence numbers were verified as consecutive.

## 5. Timestamp Verification

Total timestamps checked: 10,000

Valid UTC timestamps: 10,000

Invalid timestamps: 0

Result: PASS

## 6. Operating Scenario Tests

The scenario dataset contains 30 records.

| Scenario | Number of Records |
|---|---:|
| Normal | 10 |
| Warning | 10 |
| Abnormal | 10 |
| **Total** | **30** |

Measurement inspection confirmed distinct temperature and operating-speed patterns across the three simulated scenarios.

Note: These scenario values are simulated test data, not certified industrial alarm thresholds.

## 7. Software and Files

| File | Purpose |
|---|---|
| ai4i2020.csv | Original predictive maintenance dataset |
| telemetry_schema.py | Telemetry schema |
| telemetry_generator.py | Basic telemetry generator |
| multi_machine_generator.py | Multi-machine telemetry generator |
| multi_machine_telemetry.jsonl | Main 10,000-record telemetry output |
| scenario_generator.py | Operating scenario generator |
| scenario_telemetry.jsonl | Scenario test output |
| validate_telemetry.py | Automated telemetry validator |
| README.md | Project documentation |

## 8. M3 Integration Handover

The main output file for M3 integration is:

`multi_machine_telemetry.jsonl`

Each line contains one JSON telemetry message.

M3 can consume the records line by line and use:

- message_id for message identification
- machine_id for machine identification
- sequence_number for ordering checks
- timestamp_utc for timestamp processing
- measurements for sensor data
- message_type for message classification

Integration testing between M1 and M3 remains a separate activity.

## 9. Conclusion

M1 has successfully generated 10,000 simulated multi-machine telemetry records.

The implemented JSON structure, unique message IDs, machine distribution, measurement fields, sequence numbers and UTC timestamps passed the reported validation checks.

Three operating scenarios were also generated and their measurement patterns inspected.

**M1 core telemetry generation and validation are complete.**

Further end-to-end integration testing will be performed with M3.
