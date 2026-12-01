# Windows Brute-Force Detection

## Overview

This detection identifies potential brute-force attacks against Windows accounts by monitoring repeated failed authentication attempts from the same source IP address.

The detection uses Windows Security Event ID 4625, which represents a failed logon attempt.

## Detection Logic

The SPL query:

- Searches Windows authentication events.
- Filters failed logons (Event ID 4625).
- Groups events by source IP address.
- Counts failed authentication attempts.
- Identifies targeted user accounts and destination hosts.
- Triggers a detection when a source IP generates 10 or more failed attempts.

## Detection Threshold

| Parameter | Value |
|---|---|
| Event ID | 4625 |
| Minimum failed attempts | 10 |
| Grouping field | `source_ip` |
| SIEM platform | Splunk Enterprise |
| Severity | Medium |

The threshold is an initial lab configuration and should be adjusted according to the environment and normal authentication patterns.

## Simulated Attack Scenario

The synthetic dataset contains:

- 20 failed authentication attempts.
- Target account: `j.smith`.
- Source IP: `10.10.10.150`.
- Target host: `WIN-CLIENT-01`.
- Randomized intervals of 5–12 seconds between attempts.

The detection is expected to identify the source IP because it exceeds the configured threshold.

## Expected Detection Result

| Field | Expected value |
|---|---|
| Source IP | `10.10.10.150` |
| Failed attempts | 20 |
| Targeted account | `j.smith` |
| Target host | `WIN-CLIENT-01` |

## Analyst Investigation

When this detection triggers, a SOC analyst should:

1. Identify the source IP address and determine whether it is internal or external.
2. Review the targeted user accounts.
3. Examine the timestamps and frequency of failed logons.
4. Search for successful authentication events from the same source IP.
5. Check whether the targeted account experienced suspicious activity after the failed attempts.
6. Determine whether escalation or containment is necessary.

## MITRE ATT&CK Mapping

| Technique | ID | Description |
|---|---|---|
| Brute Force | T1110 | Adversary attempts to gain access by guessing credentials |

## Limitations

This detection is based on a fixed event-count threshold. It does not independently establish malicious intent.

Legitimate users entering incorrect passwords, misconfigured services, or automated systems may also generate multiple failed logons.

Additional correlation and contextual investigation are required before classifying an event as a confirmed attack.

## Status

Detection rule created. Splunk execution and validation are planned for a later lab phase.
