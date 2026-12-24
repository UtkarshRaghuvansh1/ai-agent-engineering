from retriver import load_documents, retrieve

documents = load_documents()

for name,content in documents.items():
    print(name)
    print()
    print(content)
    print("-"*50)

# ----------------------- Test Retriever Function -------------- 
filename, content = retrieve("Python")

print("\n Filename :", filename)
print("-"*50)
print(content)