# Windows Authentication Log Generator

## Overview

This component generates synthetic Windows authentication events using Python.

The purpose is to simulate authentication activity in a small enterprise environment and provide sample security data for SIEM ingestion, detection engineering, and incident investigation.

All generated events are synthetic and do not originate from real systems or users.

## Environment

| Parameter | Value |
|---|---|
| Hostname | WIN-CLIENT-01 |
| Target user | j.smith |
| Simulated attacker IP | 10.10.10.150 |
| Internal client IPs | 10.10.10.101, 10.10.10.102 |
| Output format | JSON Lines (JSONL) |
| Output file | `data/windows/windows_auth_events.jsonl` |

## Generated Events

The generator creates 25 Windows authentication events:

| Event ID | Description | Count |
|---|---|---:|
| 4625 | Failed logon attempt | 20 |
| 4624 | Successful logon | 5 |

### Simulated Brute-Force Activity

- 20 consecutive failed network logon attempts.
- Target account: `j.smith`.
- Source IP: `10.10.10.150`.
- Events are generated with randomized intervals of 5–12 seconds.
- Failure status: `0xC000006D`.

### Normal Authentication Activity

- 5 successful network logons.
- User accounts are randomly selected from a predefined list.
- Source IPs are selected from internal client addresses.
- Events are distributed at 60-second intervals.

## Event Fields

| Field | Description |
|---|---|
| `timestamp` | UTC timestamp of the event |
| `event_id` | Windows Security Event ID |
| `computer_name` | Host that generated the event |
| `source_ip` | Source IP address |
| `username` | Account involved in authentication |
| `logon_type` | Windows logon type |
| `status` | Authentication result or failure status |
| `description` | Human-readable event description |

## Detection Use Cases

The generated dataset can be used to develop and test:

- Multiple failed logon detection.
- Brute-force activity detection.
- Authentication event correlation.
- Failed and successful authentication analysis.
- Source IP-based investigation.

## Validation

The generated dataset was validated using Python JSON parsing.

Expected results:

- Total events: 25
- Event ID 4625: 20
- Event ID 4624: 5
- Valid JSON structure for every event.

## Limitations

This is a simplified simulation and does not reproduce the complete native Windows Security Event Log schema.

The dataset is intended for educational SIEM exercises and detection engineering practice, not production security monitoring.

## Technologies

- Python 3
- JSON
- JSON Lines (JSONL)
- Windows Security Event IDs
- Splunk Enterprise (planned SIEM integration)
