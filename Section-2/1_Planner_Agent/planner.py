from openai import OpenAI 
from dotenv import load_dotenv
import os

# load the env variables 
load_dotenv()

# Create a client to interact with LLM 
client = OpenAI(
    base_url= os.getenv('BASE_URL'),
    api_key= os.getenv("API_KEY")
)


# Functiom that takes user input and decides which tool to use 
def choose_tool(user_request):

    # Create a Planner Agent prompt 
    planner_agent_prompt = f"""
                        You are a AI Planner 

                        Available Tools:
                        1. get_current_time - Use when user ask current date or time 
                        2. roll_dice - Use when user ask to roll a Dice
                        3. generate_password - Use when user wants a secure password

                        If No Tool required, return none.
                        Return only Tool name

                        User Request : {user_request}
                        """

    # Send request to LLM through client 
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages= [
            {
                "role" : 'system',
                "content" : 'You are a AI Planner'
            },
            {
                "role" : 'user',
                "content" : planner_agent_prompt
            }
        ]
    )

    # Return the Response 
    return response.choices[0].message.content.strip()
    