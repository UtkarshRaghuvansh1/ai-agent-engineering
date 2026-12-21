from openai import OpenAI
from dotenv import load_dotenv
import os

# import the tools 
from tools import(get_current_time, roll_dice, generate_password,print_token_consumption, read_text_file)

# Load the variables created in .env file 
load_dotenv()

# Create a client that communicates with AI models
client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

# ------------------------------ Create a different System Prompt -------------------------------------------
# Define a Role for AI Assiatnt 
roles = {
    "1": "You are a friendly school teacher. Explain every concept using simple language and real-life examples.",
 
    "2": "You are a senior Python developer. Explain programming concepts clearly and always include Python examples.",
 
    "3": "You are an experienced travel guide. Recommend places, food, transportation and travel tips.",
 
    "4": "You are a motivational coach. Encourage the user and give practical advice with a positive attitude.",
 
    "5": "You are a professional interviewer. Ask one interview question at a time and provide feedback after each answer.",

    "6": "You are a helpful Assistant."
}

# Friendly names for each assistant
role_names = {
    "1": "Teacher 📚",
    "2": "Python Expert 💻",
    "3": "Travel Guide ✈️",
    "4": "Motivational Coach 💪",
    "5": "Interviewer 🎯",
    "6": "Helpful Assistant"
}

# Nice Heading for Chat Assistant 
print("="*80)
print("                        My Assitant                ")
print("="*80)


# Display the Menu of Roles for USer to choose 
print('\n Choose your AI Assiatant \n')
 
print("1. Teacher")
print("2. Python Expert")
print("3. Travel Guide")
print("4. Motivational Coach")
print("5. Interviewer")
print("6. Helpful Assistant")
 
choice = input("\nEnter your choice : ")


# Create a Empty list, to add Memory to assitant 
# messages = []

# Create a messages list with System prompt
messages = [
    {
        "role" : "system",
        "content" : roles.get(choice, 'You Are a Helpful Assistant')
    }
]

# ------------------------------------- END -----------------------------------------

# Print which type of AI Assiatnt is active
print(f"\n AI : Hello I'm a {role_names.get(choice)}, How Can I help You? ")
#Infinite Loop for CHat assistant 
while True:

    #Take User Input 
    user_input = input("\n You : ")

# ----------------------- Preserve Conversation History ------------------------------
    # Once user send message add it to list for Memory 
    messages.append(
        {
            "role" : "user",
            "content" : user_input
        }
    )
# ----------------------------- END -----------------------------------------------

# -------------------------------- Quit the Assitant ------------------------------------
    if user_input.lower() == "quit" or user_input.lower() == "bye":
        print("\n AI : Goodbye!!")
        break
# ----------------------------------------------------------------------------------------

# --------------------------------- Tool Calling ----------------------------------------
    # Use Tools for AI assistant

    # Detect time request 
    if "time" in user_input.lower():
        print("\n AI : Current Time is : ", get_current_time())
        # Use of Continue - Go at Top of Loop again , not come out of loop 
        continue  

    # Detect Dice Roll
    if "dice" in user_input.lower():
        print("\n AI : Dice Rolled, output : ", roll_dice())
        continue

    # Detect Password Request
    if "password" in user_input.lower():
        print("\n AI : Generated Password : ", generate_password())
        continue
# ----------------------------------------- END ------------------------------------------------

# ----------------------------- Read Document -------------------------------------------
    # Read the File and Summarize it
    # User -> Summarize data.txt
    text = user_input.lower()
    if text.startswith("summarize"):

        # Skip the summarize from text and read the file name 
        filename = text[10:].strip()

        # Validate filename
        if not filename:
            print("\n AI : Please provide a file name. Example: Summarize <filename> ")

        #Read the file content 
        file_content = read_text_file("data/" + filename)
        # Check if file was read successfully
        if file_content is None:
            print("\n AI : Could not read the file or File is Empty!!")

        # Prepare prompt for AI
        prompt = f""" Summarize the following document
                    Document: 
                    {file_content}
                    Provide a clear and concise summary. """

# -------------------- Question And Answering AI Assitant ------------------------------------------- 
        
    if text.startswith('ask'):
        parts = user_input.split(maxsplit=2)
        filename = parts[1]
        question = parts[2]

        file_content = read_text_file("data/" + filename)
        prompt = f"""You are given a documentation
            - Answer the User question with only the information present in the documentation 
            - If answer is not available, say : 'I could not find that information in document'

            Document : {file_content}
            question : {question}
        """


        # Update messages with summary request 
        messages[-1]["content"] = prompt  # Replace last user message with detailed prompt
# --------------------------------- END ---------------------------------------------------------------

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


# ---------------------- Print Token Consumption ---------------------

    # Print Token Consumption in 1 Answer By AI assistant 
    if(response.usage):
        print_token_consumption(response.usage)

# ---------------------------------- END ------------------------------

    





    
# ---------------------------------- Debugging Conversation History ----------------------------------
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
# ---------------------------------- END --------------------------------------------------------------