import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Configuration
HOSTNAME = "WIN-CLIENT-01"
TARGET_USER = "j.smith"
ATTACKER_IP = "10.10.10.150"

OUTPUT_DIR = Path(__file__).resolve().parent / "data" / "windows"
OUTPUT_FILE = OUTPUT_DIR / "windows_auth_events.jsonl"


def generate_timestamp(start_time, offset_seconds):
    timestamp = start_time + timedelta(seconds=offset_seconds)
    return timestamp.isoformat().replace("+00:00", "Z")


def generate_event(timestamp, event_id, username, source_ip, status, description):
    return {
        "timestamp": timestamp,
        "event_id": event_id,
        "computer_name": HOSTNAME,
        "source_ip": source_ip,
        "username": username,
        "logon_type": 3,
        "status": status,
        "description": description
    }


def generate_events():
    events = []
    start_time = (
        datetime.now(timezone.utc) - timedelta(minutes=10)
    ).replace(microsecond=0)

    # Simulated brute-force activity: 20 failed logons
    elapsed_seconds = 0

    for attempt in range(20):
        elapsed_seconds += random.randint(5, 12)

        timestamp = generate_timestamp(start_time, elapsed_seconds)

        events.append(
            generate_event(
                timestamp=timestamp,
                event_id=4625,
                username=TARGET_USER,
                source_ip=ATTACKER_IP,
                status="0xC000006D",
                description="Failed network logon attempt"
            )
        )

    # Normal authentication activity: 5 successful logons
    for attempt in range(5):
        timestamp = generate_timestamp(
            start_time,
            300 + attempt * 60
        )

        events.append(
            generate_event(
                timestamp=timestamp,
                event_id=4624,
                username=random.choice(
                    ["a.jones", "m.brown", "s.wilson"]
                ),
                source_ip=random.choice(
                    ["10.10.10.101", "10.10.10.102"]
                ),
                status="SUCCESS",
                description="Successful network logon"
            )
        )

    events.sort(key=lambda event: event["timestamp"])
    return events


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    events = generate_events()

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        for event in events:
            file.write(json.dumps(event) + "\n")

    print(f"Generated {len(events)} synthetic Windows events.")
    print(f"Output file: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
