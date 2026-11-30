# Windows Security Event Schema

## Purpose

This document defines the structure of synthetic Windows Security Events used in the SOC & SIEM Detection Lab.

The events are designed to simulate authentication activity and support security monitoring, detection engineering, and incident investigation.

## Event Types

| Event ID | Description | Security Relevance |
|---|---|---|
| 4624 | Successful logon | Authentication monitoring |
| 4625 | Failed logon | Brute-force detection |
| 4672 | Special privileges assigned | Privileged account monitoring |

## Log Format

Synthetic events will be stored in JSON Lines (JSONL) format.

Each line represents one independent security event.

### Event Fields

| Field | Description |
|---|---|
| timestamp | Date and time of the event in UTC |
| event_id | Windows Security Event ID |
| computer_name | Host generating the event |
| source_ip | Source IP address |
| username | Account involved in the event |
| logon_type | Windows logon type |
| status | Authentication result |
| description | Short event description |

## Example Event

```json
{
  "timestamp": "2026-12-01T10:15:00Z",
  "event_id": 4625,
  "computer_name": "WIN-CLIENT-01",
  "source_ip": "10.10.10.150",
  "username": "j.smith",
  "logon_type": 3,
  "status": "0xC000006D",
  "description": "Failed network logon attempt"
}
```

## Initial Detection Scenario

The first detection scenario will simulate a brute-force attack involving multiple failed authentication attempts against a Windows account.

The generated events will be used to develop Splunk searches and identify suspicious authentication patterns.

**Data type:** Synthetic security events  
**Format:** JSON Lines (JSONL)  
**Primary event:** Windows Security Event ID 4625
