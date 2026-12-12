import sqlite3


# Connect to local database
connection = sqlite3.connect("hospital.db")

cursor = connection.cursor()


# patients table
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY,
    name TEXT,
    phone TEXT,
    email TEXT
)
""")


# claims table
cursor.execute("""
CREATE TABLE IF NOT EXISTS claims (
    claim_id INTEGER PRIMARY KEY,
    patient_id INTEGER,
    amount INTEGER,
    status TEXT
)
""")


# insert patient data
cursor.execute("""
INSERT OR IGNORE INTO patients
VALUES (1, 'Ravi', '9876543210', 'ravi@gmail.com')
""")

cursor.execute("""
INSERT OR IGNORE INTO patients
VALUES (2, 'Manish', '9123456780', 'manish@gmail.com')
""")


# insert claim data
cursor.execute("""
INSERT OR IGNORE INTO claims
VALUES (8841, 1, 5000, 'Approved')
""")

cursor.execute("""
INSERT OR IGNORE INTO claims
VALUES (8842, 2, 8000, 'Pending')
""")


# savingg changes...
connection.commit()

# closing database
connection.close()

print("Hospital database created successfully!")
