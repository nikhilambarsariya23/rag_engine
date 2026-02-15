import os
print(os.listdir("data"))
for filename in os.listdir("data"):
    file_path = os.path.join("data", filename)
    print(f"File: {filename}, Path: {file_path}")