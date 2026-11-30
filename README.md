# SOC & SIEM Detection Lab

A practical SOC and SIEM portfolio project focused on security monitoring, log analysis, detection engineering, incident investigation, and threat hunting.

The project simulates an enterprise IT environment using synthetic security events to demonstrate practical security operations workflows.

## Project Objectives

- Build a simulated enterprise security monitoring environment.
- Collect and analyze Windows, Linux, firewall, and VPN logs.
- Use Splunk Enterprise as the primary SIEM platform.
- Develop detection rules using SPL.
- Simulate and investigate common security incidents.
- Map detection use cases to MITRE ATT&CK.
- Document investigation procedures and findings.

## Infrastructure Architecture

The laboratory represents a fictional financial services company with a segmented network, Windows and Linux systems, firewall, VPN, and centralized security monitoring.

![SOC & SIEM Infrastructure Architecture](documentation/diagrams/soc-siem-infrastructure-architecture.drawio.png)

[Editable Draw.io diagram](documentation/diagrams/soc-siem-infrastructure-architecture.drawio)

## Technologies & Tools

- Splunk Enterprise
- SPL (Search Processing Language)
- Python
- Linux
- Windows Security Events
- Sysmon
- MITRE ATT&CK
- Sigma
- Git and GitHub
- diagrams.net

## Planned Security Use Cases

- Brute-force attacks and password spraying
- Suspicious authentication activity
- Privilege escalation
- Suspicious PowerShell execution
- Malware-like activity
- Lateral movement
- Potential data exfiltration
- Suspicious VPN access

## Project Structure

- `documentation/` – Company profile, infrastructure documentation, and architecture diagrams
- `data/` – Synthetic security event data
- `scripts/` – Python scripts for log generation and automation
- `detections/` – SPL searches and detection rules
- `investigations/` – Incident investigation reports
- `dashboards/` – SIEM dashboards

## Project Status

**Current phase:** Repository and Infrastructure Architecture

Completed:
- Repository setup
- Company profile
- Infrastructure overview
- Initial architecture diagram

Next:
- Synthetic log generation
- Splunk configuration and data ingestion
- Detection engineering
- Incident simulations and investigations

## Disclaimer

This project is intended for educational and portfolio purposes. It uses a fictional organization, simulated infrastructure, and synthetic security data.
