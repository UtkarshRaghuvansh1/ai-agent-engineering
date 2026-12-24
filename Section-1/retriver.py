from pathlib import Path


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