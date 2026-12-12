
from redact import redact_data


# Test data
test_cases = [
    "Patient Ravi Kumar",
    "Phone number is 9876543210",
    "Email is ravi@gmail.com",
    "Claim ID is 8841",
    "Patient Manish Rai, phone 9876543210"
]


print("REDACTION TEST RESULTS")
print("----------------------")

for data in test_cases:

    result = redact_data(data)

    print("\nOriginal:", data)
    print("Redacted:", result)
