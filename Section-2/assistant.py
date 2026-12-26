from openai import OpenAI
from dotenv import load_dotenv
import os
from planner import choose_tool
from tools import (get_current_time, roll_dice, generate_password)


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

# Start the Loop 
while True:

    # Take user Input 
    user_input = input('\n You : ')

    # "quit" or "bye" command to exit the Session 
    if user_input.lower() == 'quit' or user_input.lower() == 'bye':
        print('\n AI : Goodbye!!')
        break

    # Show thinking message
    print("\n AI : Thinking...", end="", flush=True)

    
    # We will choose tool to execute with help of Planner Agent
    tool = choose_tool(user_input)

    # Tool Execution
    if tool == "generate_password":
        result = generate_password()

    elif tool == "get_current_time":
        result = get_current_time()

    elif tool == "roll_dice":
        result = roll_dice()

    else:
        result = None

    # Prepare a prompt for  Assistant Agent
    prompt = f"""
            User Asked : {user_input}
            Tool Execution Result : {result}

            Answer the user naturally.
            Don't add anything from your side in the answer.
            If Tool is None then answer it from LLM model
            """

    
    
    # Create a Response using client and Prompt 
    response = client.chat.completions.create(
        model= os.getenv("MODEL"),
        messages=[{
            "role": "user",
            "content": prompt
        }]
    )

    # print the response from Assistant Agent 
    #Display response of chat assitant (overwrites "Thinking...")
    ai_reply = response.choices[0].message.content   
    print(f"\r AI : {ai_reply}                    ")

