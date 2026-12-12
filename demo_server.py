
import sqlite3
from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("Hospital Server")


# Tool 1: Get patient record
@mcp.tool()
def get_patient_record(name: str):

    connection = sqlite3.connect("hospital.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE name = ?",
        (name,)
    )

    patient = cursor.fetchone()

    connection.close()

    if patient:
        return {
            "id": patient[0],
            "name": patient[1],
            "phone": patient[2],
            "email": patient[3]
        }

    return {"error": "Patient not found"}


# tool 2: get claim details
@mcp.tool()
def get_claim(claim_id: int):

    connection = sqlite3.connect("hospital.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM claims WHERE claim_id = ?",
        (claim_id,)
    )

    claim = cursor.fetchone()

    connection.close()

    if claim:
        return {
            "claim_id": claim[0],
            "patient_id": claim[1],
            "amount": claim[2],
            "status": claim[3]
        }

    return {"error": "Claim not found"}


# tool 3: get claims using patient name
@mcp.tool()
def get_patient_claims(name: str):

    connection = sqlite3.connect("hospital.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT patients.name,
               claims.claim_id,
               claims.amount,
               claims.status

        FROM patients

        JOIN claims
        ON patients.id = claims.patient_id

        WHERE patients.name = ?
    """, (name,))

    claims = cursor.fetchall()

    connection.close()

    if claims:
        return [
            {
                "patient_name": row[0],
                "claim_id": row[1],
                "amount": row[2],
                "status": row[3]
            }
            for row in claims
        ]

    return {"error": "No claims found for this patient"}

# start MCP server
if __name__ == "__main__":
    mcp.run()
