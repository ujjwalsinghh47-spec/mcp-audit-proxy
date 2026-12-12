import json
import hashlib

LOG_FILE = "audit_log.jsonl"

def calculate_hash(data):
    text = json.dumps(data, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()

def verify_logs():
    previous_hash = "0"
    with open(LOG_FILE, "r") as file:
        for line_number, line in enumerate(file, start=1):
            entry = json.loads(line)

            #get stored hash
            stored_hash = entry["hash"]

            # remove hash before recalculating
            entry.pop("hash")

              # calculate hash again
            new_hash = calculate_hash(entry)

            #check previous hash
            if entry["previous_hash"] != previous_hash:
                print("Tampering detected at entry:", line_number)
                return

            # check current hash..
            if stored_hash != new_hash:
                print("Tampering detected at entry:", line_number)
                return

            previous_hash = stored_hash

    print("All logs are verified!")
    print("No tampering detected.")


# run verification
verify_logs()
