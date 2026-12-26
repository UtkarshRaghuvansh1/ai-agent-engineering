from  datetime import datetime 
import random
import secrets
import string
import numpy as np

# Tool to get Current time of the System
def get_current_time():
    """Return the current date and time"""

    return datetime.now().strftime("%d - %m - %Y %I:%M:%S %p")



# Tool to roll a Dice
def roll_dice():
    """ Return Random Number between 1 to 6 """

    return random.randint(1,6)

# Tool to generate Random password 
def generate_password(length = 12):
    """Generate and Return a secure passwords"""

    characters = (
        string.ascii_letters + string.digits + string.punctuation
    )

    password = ""
    for _ in range(length):
        password += secrets.choice(characters)

    return password

# Tool to print the token Usage 
def print_token_consumption(response_usage):

    CONTEXT_LIMIT = 8192
    input_tokens = response_usage.prompt_tokens
    output_tokens = response_usage.completion_tokens
    total_tokens = response_usage.total_tokens

    input_usage = (input_tokens / CONTEXT_LIMIT) * 100
    context_usage = (total_tokens / CONTEXT_LIMIT) * 100
    print("\n" + "-" * 45)
    print("TOKEN USAGE")
    print("-" * 45)
    print(f"Input Tokens   : {input_tokens}")
    print(f"Output Tokens  : {output_tokens}")
    print(f"Total Tokens   : {total_tokens}")
    print(f"Input Context Usage : {input_usage:.2f}%")
    print(f"Context Usage  : {context_usage:.2f}%")
    print(f"Context Limit  : {CONTEXT_LIMIT}")
    print("-" * 45)


# Tool to read File 
def read_text_file(filename):
    try:
        with open(filename, "r") as file:
            return file.read()

    except FileNotFoundError:
        return "Error : File not found!!"


# Tool to calculate Cosine Similarity 
def cosine_similarity(embedding1, embedding2):

    # Convert embeddings into numpy array 
    vect_1 = np.array(embedding1)
    vect_2 = np.array(embedding2)

    # Calc the dot product 
    dot_prod = np.dot(vect_1, vect_2)

    # Calc the Magnitude of Vector 
    vect_1_mag = np.linalg.norm(vect_1)
    vect_2_mag = np.linalg.norm(vect_2)

    # Calc the similarit between 2 vectors 
    similarity = dot_prod /(vect_1_mag * vect_2_mag)

    return similarity



# Test these Tools

# print(get_current_time())
# print(roll_dice())
# print(generate_password())
# print(read_text_file(
#    "data/data.txt"
# ))