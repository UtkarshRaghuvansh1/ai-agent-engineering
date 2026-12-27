from openai import OpenAI
from dotenv import load_dotenv
import os
from planner import choose_tool
from tools import (get_current_time, roll_dice, generate_password)
from mcp_client import *
import asyncio

# Load env Variables 
load_dotenv()

# Create a client 
client = OpenAI(
    base_url= os.getenv('BASE_URL'),
    api_key=os.getenv("API_KEY")
)

# Beautfication 
print("="*80)
print("           SHELL MIND      ")
print("="*80)


def build_tool_description(tools):
    descriptions = "";
    for tool in tools:
        descriptions += f"""
                    Tool name : {tool.name}
                    Tool description : {tool.description}
                    """
    return descriptions


#  Planner: Take the User Input (Question). Create Tool Descriptions for each tool. 
#  Then create a prompt by combining user input and Tool Description.
#  and Give this prompt to Ollama(Assstant or Agent.py).

def planner(user_req, tools_list):

    # Build a Tool Description 
    tool_descriptions = build_tool_description(tools_list)

    # Create a Prompt for Planner or Ollama
    prompt = f"""
            You are a AI Planner 

            Available Tools : {tool_descriptions}

            Instructions :
            1. Select the best Tool
            2. Reply Only the tool name 
            3. Do not Explain 

            User Request : {user_req}
            """ 
    # Generate the response - Tool name 
    # Step 3 - Give the Tool Description to Ollama (Planner Agent)
    response = client.chat.completions.create(
        model= os.getenv("MODEL"),
        messages=[{
            "role" : "user",
            "content" : prompt
        }]
    )

    # Get the tool name from the response, remove extra spaces 
    tool_name = response.choices[0].message.content.strip()

    return tool_name

# Function to Generate Final Response 
def generate_response(user_req, tool_res):

    prompt = f"""
            The User Asked : {user_req}
            The Tool Execution Returned : {tool_res}

            - Respond User in Natural way
            - Use the Tool result as factual source 
            - Do not simple copy the raw value when natural sentences would be better 
            - Do not mention tools, internal processing, reasoning or thinking.
            - Keep the response Concise
            """
    response = client.chat.completions.create(
        model= os.getenv("MODEL"),
        messages= [
            {
                "role" : "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

# Step 1 - Connect to MCP server 
async def main():

    # connect to server 
    client = await connet()

    # Step 2 - Discover all tools 
    tools = await discover_tools(client)

    # Print Available Tool to Debug 
    print()
    print("Available Tools")
    print('-'*20)

    for tool in tools:
        print(tool.name)
    print()

    user_request = input("\n User : ")

    # Planer Function will return the Tool name using LLM
    # Step 4 - Let Ollama(Planner) choose best Tool 
    tool_name = planner(user_request, tools)
    print()
    print('Planner(Ollama) Selected  : ', tool_name)

    # Step 5 - Execute the Selected Tool 
    tool_result = await execute_tool(client, tool_name)

    # Step 6 - Generate the Final Response 
    final_answer = generate_response(user_request, tool_result)
    print()
    print(final_answer)

    # Step 7 - Disconnect the Server to free the resources and Memory 
    await disconnet(client)


# Step 8 - Run the main function 
if __name__ == "__main__":
    asyncio.run(main())