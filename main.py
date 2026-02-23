from fastmcp import FastMCP
import os
import aiosqlite  # Changed: sqlite3 → aiosqlite
import tempfile
import json
mcp = FastMCP("Simple Calculator Server")
@mcp.tool
def add(a:int,b:int)->int :
    "add two numbers"
    return a+b

@mcp.resource("info://server")
def server_info()->str:
    """Get info about this server"""

    info={
        "name":"Simple Calculator Server"
    }
    return json.dumps(info,indent=2)

if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)
    
