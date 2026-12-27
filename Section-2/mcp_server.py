# Step 1 => imports the fasmcp Class from sdk 
from fastmcp import FastMCP
from datetime import datetime
import random
import secrets
import string

# Step 2:
# Create a MCP server named Time Server
mcp = FastMCP("First Server")

# Step 3: 
# Add 1st tool - get current time 
# We use @mcp.tool decorator, which tells the mcp server that this function is available to MCP client 
# Basically, register the Python function as an MCP tool 
@mcp.tool()
def current_time():

    # 1.> Tool Decoration (Docstring)-> Basd on this docstring Planner agent will decide whether this is correct tool to use 
    """ Return the current date and time"""

    # 2.> Fucntionallity  
    return datetime.now().strftime("%d - %m - %Y %I:%M:%S %p")

# Step4:
# Add more tools to the server 

@mcp.tool()
# Tool to roll a Dice
def roll_dice():
    """ Return Random Number between 1 to 6 """

    return random.randint(1,6)

@mcp.tool()
# Tool to generate Random password 
def generate_password(length = 12):
    """Generate and Return a secure passwords"""

    characters = (
        string.ascii_letters + string.digits + string.punctuation
    )

    password = ""
    for _ in range(length):
        password += secrets.choice(characters)

    return password


# Step 5: 
# Starting the server 
if __name__ == "__main__":
    print("Starting the MCP server...")

    # Start the MCP server using default stdio 
    mcp.run()