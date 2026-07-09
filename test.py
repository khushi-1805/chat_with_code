import pickle

with open("vector_db/langchain/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

print(len(chunks))