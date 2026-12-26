
# Build 1st AI Assitant 
- Before building the 1st AI Assitant we shoud know what I assistant is.
## What is AI Assistant?

- It is a softeare application  that understand your instructions and generate useful response
- So AI Assitant respond to your query **But it does not know what to do on its own**

- Them comes AI Agent in a picture

## What is AI Agent?
- An AI Agent is simply an AI Assistant with additional capabilities likr:
    - Planning
    - Using Tools
    - Remembering things
    - Taking action

## How AI Assitant answers questions?
![AI Assistant Flow Diagram](./images/how_ai_assistant_answer_questions.png)

## What is AI Model 
- It is a brain of AI Assitant
- It has learned/trained on large amount of data from Internet, books, article, websites & publicaly available 

- If you ask Question to AI model --> It predicts most appropriate response from its learning 

## Where does AI model run?
### Cloud models 
- Model is hosted on someone's server and our program sends request over internet and get response from those servers
- Examples : Google, Anthropic, OpenAI, Groq e.t.c
### Local Models 
- Run on our local machine
- Advantage
    - free
    - Private
    - Easy to install
    - Greate for learning as Begineer
- Example : Ollama

## What is API?
- Apllication user interface
- API is the way or an interface by which 2 software communicate with each other
- We do not need to know what end software is doing internally, we just make request and get respond 
![API](./images/API.png)

## Lets Start with Configuration for AI Assiatnt 

### Step 1: Install Python
- Python is one of the easiest programming languages to learn, and it has become the most popular language for Artificial Intelligence.
- If Python is already installed on your computer, you can skip this step.
- Check Your Python Installation
- Open the Command Prompt (Windows) or Terminal (macOS/Linux) and type:
```cmd
python --version
or
python3 --version
```
- You should see something similar to:
```txt
Python 3.12.5
```
- If you see the version number, Python is installed correctly.
- If you get an error such as:
```txt
python is not recognized...
```
- then install Python before continuing.
- https://www.python.org/downloads/

### Step 2: Install Visual Studio Code
- https://code.visualstudio.com/download

### Step 3: Install Ollama
- https://ollama.com/download

### Step 4: Download Your First AI Model
- To download it, open the terminal and run:
```cmd
ollama pull qwen3:4b
ollama pull qwen3:1.7b
```

### Step 5: Verify That Ollama Is Working
- Run the following command:
```cmd
ollama run qwen3:4b
```

### Step 6: Create Your Project Folder
- Let's organize our work from the very beginning.
- Create a folder named:
```txt
AI-Agent-Development or AI-Agent
```

### Step 7: Open the Project in VS Code

### Step 8: Create a Virtual Environment
- Open the integrated terminal in VS Code and run:
```cmd
python -m venv .venv
```
- This creates a new folder named .venv.
- Next, activate the virtual environment.
- Windows
```txt
.venv\Scripts\activate
```

### Step 9: Install the Required Python Library
- We'll use a single Python package that provides an OpenAI-compatible client. 
- Since Ollama supports this standard, the same code can later work with many other AI providers.
Run:
```cmd
pip install openai python-dotenv
```
## Lets Build 1st AI Assitant 

### Cerate a env file 
- Once the virtual env is setup 
- create a **.env** file 
- Inside it add following content:
```txt
// This tells our Python program where the Ollama API server is running.
BASE_URL=http://localhost:11434/v1

// The OpenAI Python client expects an API key.
// For our local Ollama setup, we can use ollama as a placeholder. The local Ollama server does not require this key for authentication by default.
API_KEY=ollama

// This specifies which AI model we want to use.
MODEL=qwen3:4b
```

#### Why Use a .env File?
#### Note : If you want to use cloud models you can easily update the env file woth URL, API Key, Model Name
#### Never commit real API keys to GitHub. Add .env to your .gitignore file.

### Write 1st AI program 
- Create a file **assistant.py**
- import the required packages 
#### What Are We Importing?
    - OpenAI: Client for communicating with the AI model's API.
    - load_dotenv: Loads environment variables from .env.
    - os: Allows Python to access environment variables.


```python
from openai import OpenAI
from dotenv import load_dotenv
import Os
```

- Now load the env variables 
```python
load_dotenv()
```
- Then Create a client which will communicate or send request to AI models
- Like in Software Engineering, for mostly all the software's we have **Client Server Architecture**

![AI Assistant Flow Diagram](./images/client_server_architecture.png)

```python
client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)
```
- Send request to server through client and get the response and store it in **response** variable
```python 
response = client.chat.completions.create(
    model = os.getenv("MODEL"),
    messages = [
        {
            "role" : "user"
            "content" : "What is AI?"
        }
    ]
)
```

- Display the response 
```python
print(response.choices[0].messages.content)
```
#### Congrats!! You have written your 1st AI program 😊
#### **Limitation:** But So far now our program can answeronly one predefined question. This is not very useful , we are just communicating with AI through our program 
#### **Solution:** Instead of editing code every time to ask differnet question, we will build an AI Assitant whom you can communicate throught terminal 

```txt 
===========================================
            My Assitant
===========================================
You : Hello
AI : Hello, How can i help you?
You : Write a poem 
AI : Twinkle Twinkle little start
You : quit

---- AI assiatnt quits the program ----
```

#### No Question is How can we Ask question in terminal in Python?
- Python provides a simeple function called ``` input() ```
- We will use same idea to build our AI Assitant instead of editing code each time 

### How real conversations works?
```txt
You ask Question 
    |
    v
Another person replies
    |
    v
You ask another question 
    |
    v
Again Another person replies
    |
    v
You are happy with asnwer. Conversation stops  

```

- So he keep on responding until you finish all your question 
- Like a **LOOP**

### Design for AI Assiatnt
![AI Assistant Design](./images/design_for_AI_assiatant.png)


### Build an AI assiatant 

#### Step 1 - Create assistant.py, Import the required libraries, Create an API Client

```python 
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# Create a client 
client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)
```
##### What Is Happening Here?

- We are creating a client that knows how to communicate with Ollama.

- The client uses:

    - base_url to identify the server.
    - api_key to configure the API client.

- We can now use this client to send requests to our AI model.

#### Step 2 - Add some print statement to make nice AI Heading in Terminal 
```python
print("="*80) # To repeat "=" 80 times 
print("               My Assistant          ")
print("="*80)
```

#### Step 3 - Create a Infinite Loop that exist when user types "Quit"

```python
    while True:

        # Take User Input 
        user_input = input("\n You : ")

        # If User types quit exit the loop 
        if user_input.lower() == "quit":
            print("\n AI : Goodbye!!")
            break
```
#### Step 4 - Use Client to get the response from AI model, inside the Infinite loop 
```python 
    # Use client to get the response 
    response = client.chat.completions.create(
        model= os.getenv('MODEL')
        messages=[
            {
                "role" : "user",
                "content" : "What is AI?"
            }
        ]
    )
```
##### Understanding the Code

**client.chat.completions.create()**
- Sends a chat completion request to the model.

**model**
- Specifies which model should generate the response.

**messages**
- Contains the messages sent to the model.

- Each message has two important fields:

    - role	: Identifies who sent the message
    - content :	Contains the actual message


#### Step 5 - Display the response (inside Infinite loop only )
```python 
print(response.choices[0].messages.content)
```
- The response contains a list called choices.
```txt
response.choices[0]
```
- This selects the first generated choice.

```txt
.message.content
```
- Extracts the generated text.

### Complete Code: Our First AI Assistant that can Interact

File : assistant.py 

```python 
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# Create a client 
client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

print("="*80),
print("              My Assistant          ")
print("="*80)


while True:

    # Take User Input 
    user_input = input("\n You : ")

    # If User types quit exit the loop 
    if user_input.lower() == "quit" or user_input.lower() === "bye":
        print("\n AI : Goodbye!!")
        break

     # Use client to get the response 
    response = client.chat.completions.create(
        model= os.getenv('MODEL')
        messages=[
            {
                "role" : "user",
                "content" : user_input  # This small change makes our agent dynamic 
            }
        ]
    )

    print(response.choices[0].messages.content)
```

### How to Run it ?
- Open the project folder
- Activate Virtual Environment
```bash
.venv\Scripts\activate
```
- Verify Ollama Is Running
```bash
ollama list
```
- Run the program: 
```txt
python assistant.py
```

### Start Chatting...

```txt
================================================================================
My AI Assistant
================================================================================

You : Hello

AI : Hello! How can I help you today?

You : What is Python?

AI : Python is a high-level programming language.

You : What is machine learning?

AI : Machine learning is a branch of artificial intelligence
     that enables computers to learn patterns from data.

You : bye

AI : Goodbye!!

```

#### 🎉 Congratulations! You have successfully built your first interactive AI Assistant using Python and Ollama!


## Limitations of our 1st AI Assistant 

- Although our assistant can answer questions
- But It Does Not Remember Previous Messages

- Example : 
```txt
You : My name is Utkarsh.

AI  : Nice to meet you, Utkarsh!

You : What is my name?

AI  : I don't know your name.

```

### Why Does This Happen?
```python 
messages=[
    {
        "role": "user",
        "content": user_input
    }
]

```

- Every time we send a request, we provide only the latest user message.

- The model does not receive the previous conversation.

- Solution: Maintain conversation history and send relevant previous messages with each request.

- This is an important next step.

## We will build this in Next Section : **Build_an_Assistant_that_Remenbers.md**











# Build an Assistant that Remenbers: Conversational Memory -- Making a Context available 

# Prompt Engineering : Teach your AI assitant how to act

# AI Tools: Teach your AI assistant  to use Tools

# Document AI : Teach your AI assistant to read files 

# Build a RAG system 