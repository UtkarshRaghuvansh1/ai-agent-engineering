from openai import OpenAI
from dotenv import load_dotenv
import os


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

    # We will choose tool to execute with help of Planner Agent


    # Tool Execution


    # Prepare a prompt for  Assistant Agent
    prompt = ""

    # Create a Response using client and Prompt 
    response = client.chat.completions.create(
        model= os.getenv("MODEL"),
        messages=[{
            "role": "user",
            "content": prompt
        }]
    )

    # print the response from Assistant Agent 
    print('\n AI : ', response.choices[0].message.content)

