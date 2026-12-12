
 # MCP Hospital Audit Proxy

A mini MCP-based project that connects Claude Desktop to a local hospital database through a Python MCP server and an audit proxy.

I built this project to understand how MCP communication works in practice and how we can monitor tool calls while keeping sensitive information out of audit logs.

## What does this project do?

The project allows a user to ask questions about patient records and insurance claims directly through Claude Desktop.

For example:

- Find the patient record of Ravi Kumar.
- Check his insurance claim status.
- Retrieve the claim amount.
- Summarize the information.

Claude uses MCP tools to communicate with the local hospital database and returns the result in normal language.

The audit proxy sits between Claude and the hospital server. 
    It records tool activity.
    redacts sensitive information from logs. 
    maintains a hash chain to detect modifications.

## Technologies Used
- Python
- Model Context Protocol (MCP)
- FastMCP
- SQLite
- Regular Expressions
- SHA-256 Hashing
- Claude Desktop

## Project Structure
mcp
│
├── database.py
├── hospital.db
├── demo_server.py
├── proxy.py
├── redact.py
├── chain_log.py
├── verify.py
├── test_redact.py
├── audit_log.jsonl
│
├── README.md


## Main Features

**1. Local Database**
SQLite stores sample patient records and their insurance claims.

**2. MCP Server**
The hospital server exposes tools for retrieving patient records and claim details.

**3. Audit Proxy**
The proxy receives tool requests from Claude and forwards them to the hospital MCP server.

**4. Data Redaction**
Sensitive information such as names, phone numbers and email addresses is replaced in audit logs.

**5. Hash-Chained Logging**
Each audit entry contains the hash of the previous entry. This helps identify changes in existing log entries.

**6. Verification**
The verification script checks the audit log and reports whether tampering has been detected.

# mcp-audit-proxy
A simple MCP-based hospital audit proxy that protects patient data through PII {Personally Identifiable Information} redaction and maintains tamper-evident activity logs.