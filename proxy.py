import sys
import os
import json
from pathlib import Path
from contextlib import asynccontextmanager

from mcp.server.fastmcp import FastMCP, Context
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from redact import redact_data
from chain_log import save_log


# project folder
BASE_DIR =  Path(__file__).resolve().parent

# hospital server location
SERVER_FILE = BASE_DIR / "demo_server.py"


# start hospital server when proxy starts
@asynccontextmanager
async def server_connection(server):

    params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_FILE)],
        cwd=str(BASE_DIR)
    )

    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("Hospital server connected!", file=sys.stderr)
            yield {"session": session}


# creating audit proxy MCP server
mcp = FastMCP(
    "Hospital Audit Proxy",
    lifespan=server_connection
)


# tool 1: Get patient record
@mcp.tool()
async def get_patient_record(name: str, ctx: Context):

    session = ctx.request_context.lifespan_context["session"]

    result = await session.call_tool("get_patient_record", {"name": name})
    result_text = str(result.content)

    safe_args = redact_data(json.dumps({"name": name}))
    safe_result = redact_data(result_text)

    save_log("get_patient_record", {"data": safe_args}, safe_result)

    return result_text

# tool 2: get claim details
@mcp.tool()
async def get_claim(claim_id: int, ctx: Context):

    session = ctx.request_context.lifespan_context["session"]

    result = await session.call_tool("get_claim", {"claim_id": claim_id})
    result_text = str(result.content)

    safe_args = redact_data(json.dumps({"claim_id": claim_id}))
    safe_result = redact_data(result_text)

    save_log("get_claim", {"data": safe_args}, safe_result)

    return result_text

# tool 3: get patient claims
@mcp.tool()
async def get_patient_claims(name: str, ctx: Context):

    session = ctx.request_context.lifespan_context["session"]

    result = await session.call_tool("get_patient_claims", {"name": name})
    result_text = str(result.content)

    safe_args = redact_data(json.dumps({"name": name}))
    safe_result = redact_data(result_text)

    save_log("get_patient_claims", {"data": safe_args}, safe_result)

    return result_text

# start proxy server
if __name__ == "__main__":
    os.chdir(BASE_DIR)
    mcp.run()
