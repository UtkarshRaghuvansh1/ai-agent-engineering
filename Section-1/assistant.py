from openai import OpenAI
from dotenv import load_dotenv
import os

# Load the variables created in .env file 
load_dotenv()

# Create a client that communicates with AI models
client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

# Nice Heading for Chat Assistant 
print("="*80)
print("                        My Assitant                ")
print("="*80)

# Create a Empty list, to add Memory to assitant 
messages = []

#Infinite Loop for CHat assistant 
while True:

    #Take User Input 
    user_input = input("\n You : ")

    # Once user send message add it to list for Memory 
    messages.append(
        {
            "role" : "user",
            "content" : user_input
        }
    )
    if user_input.lower() == "quit" or user_input.lower() == "bye":
        print("\n AI : Goodbye!!")
        break

    # Show loading message
    print("\n AI : Thinking...", end="", flush=True)

    #Send a quetsion to AI model 
    response = client.chat.completions.create(
        model = os.getenv("MODEL"),
        messages = messages
    )

    #Display response of chat assitant (overwrites "Thinking...")
    ai_reply = response.choices[0].message.content   
    print(f"\r AI : {ai_reply}                    ")

    # Once AI replies store it to messages for Memory of conversation 
    messages.append(
        { 
            "role" : "assistant",
            "content" : ai_reply 
        }
    )





    

    # For Debugging purpose to see the conversation history we can use below methods 
    """
    ## One way of doing it 

    print('\n ---------------------- Conversation History -------------------')
    
        for msg in messages:
            print(msg)
    
    print('\n-----------------------------------------------------------------')

    ## Below is a optimized way of doing it, Output be much cleaner 
   
    
    print('\n ---------------------- Conversation History -------------------')
        
    for msg in messages:
        print(f"{msg['role'].title()} : {msg['content']}")
    
    print('\n-----------------------------------------------------------------')

    """
