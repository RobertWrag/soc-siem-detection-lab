# Infrastructure Overview – Adriatic Financial Services d.o.o.

## 1. Infrastructure Overview

Adriatic Financial Services operates a simulated small enterprise IT infrastructure supporting 50 employees across five business departments.

The infrastructure is designed for security monitoring and incident investigation using Splunk Enterprise as the central Security Information and Event Management (SIEM) platform.

The environment consists of Windows and Linux systems, network security infrastructure, firewall monitoring, and remote VPN connectivity.

All infrastructure components and network configurations are fictional and created exclusively for this educational project.

## 2. Network Architecture

The simulated network uses logical segmentation to separate employee workstations, servers, administrative systems, guest devices, and remote VPN users.

### 2.1 Network Segmentation

| VLAN ID | VLAN Name | Network | Purpose |
|---|---|---|---|
| 10 | USERS | 10.10.10.0/24 | Employee workstations |
| 20 | SERVERS | 10.10.20.0/24 | Windows and Linux servers |
| 30 | MANAGEMENT | 10.10.30.0/24 | Infrastructure administration |
| 40 | GUEST | 10.10.40.0/24 | Guest network access |
| 50 | VPN | 10.10.50.0/24 | Remote employee connectivity |

The firewall provides network security controls and manages communication between network segments.

## 3. Infrastructure Asset Inventory

The laboratory uses the following representative infrastructure components.

| Hostname | IP Address | Operating System / Role | Network |
|---|---|---|---|
| DC01 | 10.10.20.10 | Windows Server – Active Directory / DNS | VLAN 20 |
| SPLUNK01 | 10.10.20.20 | Linux – Splunk Enterprise | VLAN 20 |
| LINUX01 | 10.10.20.30 | Linux Application Server | VLAN 20 |
| FW01 | 10.10.30.10 | Firewall Management Interface | VLAN 30 |
| WIN-CLIENT-01 | 10.10.10.101 | Windows 11 Workstation | VLAN 10 |
| WIN-CLIENT-02 | 10.10.10.102 | Windows 11 Workstation | VLAN 10 |

Additional employee workstations are represented logically through synthetic log data.

The VPN service is hosted on the firewall, using the 10.10.50.0/24 address pool for remote users.

## 4. Infrastructure Components

### 4.1 Windows Environment

The Windows infrastructure provides centralized identity and access management.

Primary components:

- Windows Server.
- Active Directory Domain Services.
- DNS.
- Windows 11 employee workstations.
- Windows Security Event Logging.
- Sysmon endpoint monitoring.

Security monitoring focuses on authentication activity, account management, privilege assignments, and process execution.

### 4.2 Linux Environment

The Linux infrastructure hosts internal application services and administrative functions.

Primary components:

- Linux Application Server.
- SSH remote administration.
- Linux authentication logs.
- System activity logs.
- Sudo and privilege usage monitoring.

Security monitoring focuses on SSH authentication, failed login attempts, suspicious administrative activity, and system events.

### 4.3 Firewall Infrastructure

The firewall provides network access control and traffic inspection between internal network segments and external networks.

Security monitoring includes:

- Allowed and denied connections.
- Suspicious inbound traffic.
- Unusual outbound connections.
- Port scanning indicators.
- Unexpected communication between network segments.

### 4.4 VPN Infrastructure

The VPN service provides secure remote access for authorized employees.

Security monitoring includes:

- Successful VPN authentication.
- Failed authentication attempts.
- Unusual login patterns.
- Multiple authentication failures.
- Suspicious remote access activity.
- VPN session establishment and termination.

## 5. SIEM Architecture

Splunk Enterprise is the central SIEM platform responsible for collecting, indexing, searching, and analyzing security events.

The simulated event sources include:

| Source | Data Type | Monitoring Objective |
|---|---|---|
| DC01 | Windows Security Events | Authentication and account activity |
| WIN-CLIENT-01 | Windows Security / Sysmon | Endpoint activity |
| WIN-CLIENT-02 | Windows Security / Sysmon | Endpoint activity |
| LINUX01 | auth.log / syslog | Linux authentication and system events |
| FW01 | Firewall logs | Network traffic and security events |
| VPN | VPN authentication logs | Remote access monitoring |

The project will initially use synthetic log files to simulate these data sources.

The log data will be ingested into Splunk for security analysis and detection development.

## 6. Network Addressing

All IP addresses use private IPv4 address space.

The network design is intended exclusively for the simulated laboratory environment.

Default gateway addresses are planned as 10.10.X.1 for each respective VLAN, subject to the final firewall configuration.

The VPN address pool is reserved for simulated remote access sessions.

## 7. Security Monitoring Objectives

The SOC laboratory will monitor the following activities:

1. Authentication failures and suspicious login patterns.
2. Unauthorized account access.
3. Privileged account modifications.
4. Suspicious process execution.
5. Linux SSH authentication anomalies.
6. Firewall-denied connections.
7. Unusual outbound network traffic.
8. Suspicious VPN sessions.
9. Potential lateral movement.
10. Indicators of possible data exfiltration.

## 8. Data Collection and Processing

The initial implementation uses Python-generated synthetic security events.

The planned data flow is:

1. Generate synthetic security events.
2. Organize events by source and log type.
3. Import log files into Splunk.
4. Normalize and analyze event data.
5. Develop SPL-based detection searches.
6. Configure alerts and dashboards.
7. Investigate simulated security incidents.

## 9. Architecture Limitations

This is a logical infrastructure model rather than a fully deployed production environment.

Some infrastructure components will be represented through synthetic data rather than dedicated virtual machines.

All security incidents, users, hostnames, network addresses, and activity patterns are fictional.

The project does not use real organizational security logs or confidential information.
