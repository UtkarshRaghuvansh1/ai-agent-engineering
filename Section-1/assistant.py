from openai import OpenAI, APIError
from pathlib import Path

from dotenv import load_dotenv
import os

# import the tools 
from tools import(get_current_time, roll_dice, generate_password,print_token_consumption, read_text_file, cosine_similarity)

# Import retrive.py functions 
from retriver import (load_documents, generate_embedding)


# ------------------------------------- Load Knowledge Base + Embed all docs ------------
# Load all the documents first 
documents = load_documents()

# Generate Embeddings of the documents
docments_embedding = {}

for filename, content in documents.items():
    docments_embedding[filename] = generate_embedding(content)

# -------------------------------------------- END --------------------------------------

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
 

# Handling Edge Case 
choice = input("\nChoose a style (Enter for Helpful Assistant): ").strip() or "6"

# Handling Edge Case 
if choice not in roles:
    print("Unknown style. Using Helpful Assistant.")
    choice = "6"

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

# Resolve the data folder relative to this script, not the working directory.
DATA_DIR = (Path(__file__).resolve().parent / "data").resolve()
# If RAG score is below this then nowmal chat 
MIN_RAG_SCORE = 0.65
knowledge_index = None  # Build and cache the index on the first search.

# Store function references so tools run only when their command is entered.
tool_commands = {
    "time": get_current_time,
    "roll dice": roll_dice,
    "generate password": generate_password,
}


# Help commands 
help_text = (
    "\nType a message to chat, or use one of these commands:\n"
    "  ask <filename> <question> => To activate Q&A capabilities of Assistant \n"
    "  summarize <filename> => To activate summarizing a document capabilities of Assistant\n"
    "  search <question> => To Activate RAG Capabilties of Assistant\n"
    "  time | roll dice | generate password\n"
    "  help | quit | bye"
)
print(help_text)

#Infinite Loop for CHat assistant 
while True:

    #Take User Input 
    user_input = input("\n You : ")

    # No user Input continue
    if not user_input:
        continue

    # Lowercase the command but preserve the filename and question as typed.
    parts = user_input.split(maxsplit=1)
    command = parts[0].lower()
    arguments = parts[1] if len(parts) == 2 else ""

    # Match local commands against the entire input, not a substring.
    # For example, "What is the timeline?" won't trigger the time tool.
    full_command = " ".join(user_input.lower().split())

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
    if full_command in {"quit", "bye"}:
        print("\nAI: Goodbye!")
        break

    if full_command == "help":
        print(help_text)
        continue
# ----------------------- Tool Calling --------------------------------------------------
    if full_command in tool_commands:
        print(f"\nAI: {tool_commands[full_command]()}")
        continue  # Local tools don't need a model call or a history entry.
# --------------------------- END -------------------------------------------------------------


# ----------------------------- Variable to check when to use RAG | Q&A Document ------------------------------ 
    requested_prompt = user_input.lower()
    is_document_command = requested_prompt.startswith(("summarize ", "ask "))

# -------------------------------------------- END ----------------------------------------------

# ----------------------------- Read Document -------------------------------------------
    # Read the File and Summarize it
    # User -> Summarize data.txt   
    if requested_prompt.startswith("summarize"):

        # Skip the summarize from text and read the file name 
        filename = requested_prompt[10:].strip()

        # Validate filename
        if not filename:
            print("\n AI : Please provide a file name. Example: Summarize <filename> ")

        #Read the file content 
        file_content = read_text_file("data/" + filename)
        # Check if file was read successfully
        if file_content is None:
            print("\n AI : Could not read the file or File is Empty!!")

        # Prepare prompt for AI
        summarize_file_prompt = f""" Summarize the following document
                    Document: 
                    {file_content}
                    Provide a clear and concise summary. """

        # Update messages with summary request 
        messages[-1]["content"] = summarize_file_prompt  # Replace last user message with detailed prompt

# -------------------- Question And Answering AI Assitant ------------------------------------------- 
        
    if requested_prompt.startswith('ask'):
        parts = user_input.split(maxsplit=2)
        filename = parts[1]
        question = parts[2]

        file_content = read_text_file("data/" + filename)
        ques_ans_prompt = f"""You are given a documentation
            - Answer the User question with only the information present in the documentation 
            - If answer is not available, say : 'I could not find that information in document'

            Document : {file_content}
            question : {question}
        """


        # Update messages with summary request 
        messages[-1]["content"] = ques_ans_prompt  # Replace last user message with detailed prompt
# --------------------------------- END ---------------------------------------------------------------

# --------------------------------- RAG --------------------------------------------------------------

    # If User send normal greeting then no need to run below code to handle this situation 
    is_greeting = requested_prompt.rstrip("!.?") in {"hi", "hello", "hey"}

    # is_document_command - to check whether we need RAG 
    # is_greeting - to check if normal greeting message 
    # documents_embedding - to check if embeeding of Knowledge base is present 
    if not is_document_command and not is_greeting and docments_embedding:

        # Embedding of user query 
        user_input_embedding = generate_embedding(user_input)

        # variable to find max similarity score 
        best_score = -1

        # variable to tell which final doc to select based on score 
        best_document = None

        for filename, embedding in docments_embedding.items():

            # find similarity score with each doc 1 by 1 
            similarity_score = cosine_similarity(user_input_embedding, embedding)

            if similarity_score > best_score and similarity_score >=MIN_RAG_SCORE:
                best_score = similarity_score
                best_document = filename

        # If Cutoff Score is cleared then Answer using best document 
        if best_document is not None:

            # Retrive the Document 
            context = documents[best_document]

            # Builf the Prompt for AI 
            rag_prompt = f"""
                        Answer the question using only the following information 
                        Context : {context}
                        Question : {user_input}
                        """

            # Update messages with summary request 
            messages[-1]["content"] = rag_prompt  # Replace last user message with detailed prompt


# ------------------------------------ END -----------------------------------------------------------------

    # Show thinking message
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
    if(response.usage and user_input.lower() == 'usage'):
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