import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="events"
)

print("\n===== COLLECTION COUNT =====")
print(collection.count())

print("\n===== COLLECTION DATA =====")

data = collection.get(
    include=["documents", "metadatas", "embeddings"]
)

print(data["ids"])

print(data["documents"])

print(data["metadatas"])

print("\nEmbeddings (First 10 values only):")

for i, embedding in enumerate(data["embeddings"]):
    print(f"\nEmbedding {i+1}")
    print(embedding[:10])