set1 = {'mango', 'banana', 'grapes'}
set2 = {'banana', 'grapes', 'orange'}
print(set1.intersection(set2))  # Output: {'banana', 'grapes'}
docs = [
    "delhi is capital of india",
    "london is capital of england",
    "newyork is capital of usa"
]
def preprocess(text):
    return text.lower().replace("?", "").split()

query = "what is capital of india"
query_words = set(preprocess(query))
#print(query_words)
best_score = 0
besstIndex = -1
for idx, doc in enumerate(docs):
    doc_words = set(preprocess(doc))
    common_words = query_words.intersection(doc_words)
    score = len(common_words)
    if score > best_score:
        best_score = score
        besstIndex = idx
    print(f"Doc {idx} score: {score}")
print(f"Best document index: {besstIndex}, Best score: {best_score}")