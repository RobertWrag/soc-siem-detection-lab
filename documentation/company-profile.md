# Company Profile – Adriatic Financial Services d.o.o.

## 1. Company Overview

Adriatic Financial Services d.o.o. is a fictional financial services company based in Zagreb, Croatia.

The organization provides financial consulting, business analysis, and financial administration services to corporate and individual clients.

This company is created exclusively for the SOC & SIEM Detection Lab project. All employees, systems, identities, security events, and infrastructure described in this repository are fictional and used for educational and simulation purposes.

## 2. Company Information

| Attribute | Description |
|---|---|
| Company Name | Adriatic Financial Services d.o.o. |
| Industry | Financial Services |
| Headquarters | Zagreb, Croatia |
| Number of Employees | 50 |
| Office Locations | 1 |
| IT Environment | Windows and Linux |
| Network Security | Firewall and VPN |
| SIEM Platform | Splunk Enterprise |
| Security Operations | Simulated SOC Environment |

## 3. Organizational Structure

The company consists of five departments.

| Department | Employees | Primary Responsibilities |
|---|---:|---|
| Management | 3 | Business management and strategic decisions |
| Finance | 10 | Financial operations and accounting |
| Human Resources | 4 | Employee administration and HR records |
| IT | 6 | Infrastructure, systems administration, and technical support |
| Operations | 27 | Daily business operations and client services |
| **Total** | **50** | |

## 4. IT Infrastructure Overview

The company operates a centralized IT environment supporting its 50 employees.

The infrastructure consists of the following components:

### 4.1 Windows Environment

- Windows 10/11 employee workstations.
- Windows Server infrastructure.
- Active Directory for centralized identity and access management.
- DNS services for internal name resolution.
- Centralized authentication and user account management.

### 4.2 Linux Environment

- Linux application servers.
- Internal business services.
- SSH-based administrative access.
- System authentication and security logging.

### 4.3 Network Infrastructure

- Enterprise firewall for network traffic inspection and access control.
- Internal LAN connecting employee workstations and servers.
- Network segmentation for different business functions.
- VPN connectivity for authorized remote employees.

### 4.4 Security Monitoring Infrastructure

Splunk Enterprise serves as the central SIEM platform.

The laboratory will simulate the collection and analysis of security events from:

- Windows Security Event Logs.
- Linux authentication and system logs.
- Firewall traffic and security logs.
- VPN authentication and connection logs.
- Network security events.

## 5. Security Objectives

The organization aims to maintain the confidentiality, integrity, and availability of its information systems.

The simulated SOC environment focuses on the following security objectives:

1. Detect unauthorized access attempts.
2. Identify suspicious authentication activity.
3. Monitor privileged account usage.
4. Detect potentially malicious processes and system activity.
5. Identify suspicious network connections.
6. Monitor VPN access and remote authentication.
7. Investigate potential security incidents.
8. Document findings and recommend remediation measures.

## 6. SOC & SIEM Laboratory Scope

This project simulates the activities of a Security Operations Center monitoring the company's IT infrastructure.

The laboratory will demonstrate:

- Security Information and Event Management (SIEM).
- Log collection and analysis.
- Security monitoring and alerting.
- Detection engineering using Splunk SPL.
- Incident investigation and response.
- Threat hunting.
- MITRE ATT&CK framework mapping.
- Python-based synthetic log generation.
- Security incident reporting.

## 7. Data and Simulation Disclaimer

This repository uses exclusively synthetic data and simulated security scenarios.

No real employee information, production logs, credentials, confidential business information, or actual security incidents are used.

All IP addresses, usernames, hostnames, timestamps, and security events are generated for educational and demonstration purposes.

The project does not represent a production SOC environment.
