import sys
import json
import hashlib
from datetime import datetime


LOG_FILE = "audit_log.jsonl"


def calculate_hash(data):
    text = json.dumps(data, sort_keys=True)

    # Generate SHA-256 hash
    return hashlib.sha256(text.encode()).hexdigest()


def save_log(tool_name, arguments, result):

    # Read previous hash
    previous_hash = "0"

    try:
        with open(LOG_FILE, "r") as file:
            lines = file.readlines()

            if lines:
                last_entry = json.loads(lines[-1])
                previous_hash = last_entry["hash"]

    except FileNotFoundError:
        pass

    # create new log entry
    entry = {
        "timestamp": datetime.now().isoformat(),
        "tool": tool_name,
        "arguments": arguments,
        "result": result,
        "previous_hash": previous_hash
    }

    # calculatinggg current entry hashhh
    entry["hash"] = calculate_hash(entry)

    # save entry in JSONL file
    with open(LOG_FILE, "a") as file:
        file.write(json.dumps(entry) + "\n")

    print("Activity saved successfully!", file=sys.stderr)


# testing
if __name__ == "__main__":

    save_log(
        "get_patient_record",
        {"name": "Ravi Kumar"},
        {"status": "success"}
    )

    save_log(
        "get_claim",
        {"claim_id": 8841},
        {"amount": 5000}
    )