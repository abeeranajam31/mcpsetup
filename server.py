from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv("../.env")

# Create an MCP server
mcp = FastMCP(
    name="Calculator",
    host="0.0.0.0",  # only used for SSE m (localhost)
    port=8050,  # only used for SSE m (set this to any port)
    stateless_http=True,
)

# 
# Add a simple calculator tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b


# Run the server
if __name__ == "__main__":
    m = "sse"

    if m == "stdio":
        print("Running server with stdio m")
        mcp.run(m="stdio")
    elif m == "sse":
        print("Running server with SSE m")
        mcp.run(m="sse")
    elif m == "streamable-http":
        print("Running server with Streamable HTTP m")
        mcp.run(m="streamable-http")
    else:
        raise ValueError(f"Unknown m: {m}")