import re
import hashlib


def generate_hash(value):
    result = hashlib.sha256(value.encode())
    return result.hexdigest()[:4]


def redact_data(text):

    # redact ID numbers firstlyy
    text = re.sub(
        r'\b\d{4}\b',
        lambda m: "[REDACTED:ID#" + generate_hash(m.group()) + "]",
        text
    )

    #redact phone numbers
    text = re.sub(
        r'\b\d{10}\b',
        lambda m: "[REDACTED:PHONE#" + generate_hash(m.group()) + "]",
        text
    )

    # redact emails
    text = re.sub(
        r'\b[\w.-]+@[\w.-]+\.\w+\b',
        lambda m: "[REDACTED:EMAIL#" + generate_hash(m.group()) + "]",
        text
    )

    # redact names
    names = ["Ravi Kumar", "Manish Rai"]

    for name in names:
        text = re.sub(
            re.escape(name),
            "[REDACTED:NAME#" + generate_hash(name) + "]",
            text,
            flags=re.IGNORECASE
        )
    return text


#testing
if __name__ == "__main__":

    data = 'Patient Ravi Kumar, phone 9876543210, email ravi@gmail.com, claim ID 8841'

    print("Original Data:")
    print(data)

    print("\nRedacted Data:")
    print(redact_data(data))