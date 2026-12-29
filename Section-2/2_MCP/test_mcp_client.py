import asyncio
from mcp_client import *

async def main():

    # Connect to server 
    client = await connet()

    # Discover tools 
    tools = await discover_tools(client)

    # Print the Tools 
    print()
    print("Available Tools")
    print("---------------------")
    for tool in tools:
        # Tool will have name and description
        print(f"\n Tool Name : {tool.name} \n Tool Description: {tool.description}\n")

    # Execute the Tool 
    result = await execute_tool(client, "roll_dice")

    print("Dice Result : ", result.content[0].text)

    # Disconnect with server 
    await discover_tools(client)

asyncio.run(main())