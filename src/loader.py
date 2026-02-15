import os

def load_documents(data_path: str) -> list:
    documents = []

    for filename in os.listdir(data_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(data_path, filename)

            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
                documents.append(content)

    return documents
