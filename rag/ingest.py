from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

DOCS_FOLDER = "docs"
DB_FOLDER = "chroma_db"

documents = []

for file in Path(DOCS_FOLDER).glob("*.txt"):
    content = file.read_text(encoding="utf-8")

    documents.append(
        Document(
            page_content=content,
            metadata={"source": file.name}
        )
    )

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

vector_db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=DB_FOLDER
)

print(f"Indexed {len(chunks)} chunks")