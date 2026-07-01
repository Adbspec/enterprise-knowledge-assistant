from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

DB_FOLDER = "chroma_db"

embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory=DB_FOLDER,
    embedding_function=embeddings
)

def search_documents(query: str, k: int = 3):

    results = db.similarity_search(
        query=query,
        k=k
    )

    return results