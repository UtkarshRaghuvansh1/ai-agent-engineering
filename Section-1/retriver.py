from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load env variables 
load_dotenv()

# Crete a client to use embedding model 
client = OpenAI(
    base_url= os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Fucntion to read all Documents present in knowledge folder 
def load_documents():
    documents = {}
    folder = Path("knowledge")

    for file in folder.glob("*.txt"):
        documents[file.name] = file.read_text(encoding="utf-8")

    return documents

# Function to perform simple search 
def retrieve(questions):

    documents = load_documents()
    question = questions.lower()

    for filename, content in documents.items():

        if question in content.lower():
            return filename, content

    return None, None


# Function to calculate Embeddings
def generate_embedding(text):
    response = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=text
    )

    embedded_res = response.data[0].embedding

    return embedded_res