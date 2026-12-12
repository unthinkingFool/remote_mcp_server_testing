import math

from fastmcp import FastMCP

mcp = FastMCP("Calculator")


@mcp.tool
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@mcp.tool
def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b


@mcp.tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


@mcp.tool
def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


@mcp.tool
def power(base: float, exponent: float) -> float:
    """Raise base to the given exponent."""
    return base ** exponent


@mcp.tool
def sqrt(x: float) -> float:
    """Square root of a non-negative number."""
    if x < 0:
        raise ValueError("Cannot take the square root of a negative number.")
    return math.sqrt(x)


@mcp.tool
def modulo(a: float, b: float) -> float:
    """Remainder of a divided by b."""
    if b == 0:
        raise ValueError("Cannot take modulo by zero.")
    return a % b


AUTHOR = "Swapnil Das"  # <- replace with your name


@mcp.resource("calculator://info")
def server_info() -> str:
    """Basic information about this server."""
    return (
        f"Calculator MCP Server\n"
        f"Author: {AUTHOR}\n"
        f"Built with: FastMCP\n"
        f"Tools: add, subtract, multiply, divide, power, sqrt, modulo\n"
    )


if __name__ == "__main__":

    # mcp.run()  # stdio transport

    # moving this server to remote mcp server
    mcp.run(transport="http", host="0.0.0.0", port=8000)

