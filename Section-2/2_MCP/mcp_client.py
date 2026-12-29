from fastmcp import Client
from pathlib import Path

# Step 1 : Create a client -> Establish connection with server
# Function to establish connection with server 
async def connet():

    """
        Connect to the MCP Server
    """

    # Step 1 : Create a client -> which will contain =>  PAth to server OR URL Or Filename
    client = Client(Path("mcp_server.py"))

    # Below function is responsible for connecting with server 
    await client.__aenter__()

    # return the client object because every future operation will need this client object 
    print("Client", client)
    return client

# Step 2: Create a disconnect function to disconnect with server once operation are done
# Function to disconnect with MCP server 
async def disconnet(client):
    """
        Close the MCP connection
    """

    await client.__aexit__(None, None, None)

# Step 3 : Create a function to discover the list of Tools 
# Function to discover the tools available on MCP server 
async def discover_tools(client):
    """
        Retrieve all the tools from server 
    """

    # Use list tools function to get all tools from server 
    tools = await client.list_tools()
    return tools

# Step 4 : Create a function to execute tool 
# Function that Executes a selected tool with arguments
async def execute_tool(client, tool_name, arguments=None):

    """ Execute a Tool """

    if arguments is None:
        arguments = {}

    result = await client.call_tool(
        tool_name,
        arguments
    )

    return result 