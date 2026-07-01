# Enterprise Knowledge Assistant

An internal knowledge assistant that answers questions from company policy and guidance documents using a local retrieval-augmented generation (RAG) pipeline.

The app loads documents from `docs/`, splits them into chunks, stores embeddings in Chroma, retrieves the most relevant passages for each question, and sends that context to a local Ollama model to generate the answer.

## What It Includes

- Streamlit chat UI for asking policy questions.
- Chroma vector store for document retrieval.
- Hugging Face embeddings with `all-MiniLM-L6-v2`.
- Local LLM response generation through Ollama using `qwen3:4b`.
- Source citations shown in the UI for each retrieved document.

## Project Structure

- `ui/app.py` - Streamlit application entry point.
- `rag/ingest.py` - Builds the Chroma database from the text documents.
- `rag/retriever.py` - Runs similarity search against the vector store.
- `llm/loccal_llm.py` - Calls Ollama to generate the final answer.
- `docs/` - Source policy and guidance documents.
- `chroma_db/` - Persisted vector database generated from the documents.

## Requirements

- Python 3.12 or later.
- Ollama installed and running locally.
- The `qwen3:4b` model pulled into Ollama.

If you do not already have the model, install it with:

```bash
ollama pull qwen3:4b
```

## Installation

Create and activate a virtual environment, then install the project dependencies.

```bash
pip install -U pip
pip install .
```

## Build The Knowledge Base

Run the ingestion script to read the files in `docs/` and create or refresh the Chroma database in `chroma_db/`.

```bash
python -m rag.ingest
```

If you update any document in `docs/`, run the ingestion script again so the vector database stays in sync.

## Run The App

Start the Streamlit interface with:

```bash
streamlit run ui/app.py
```

Open the local URL shown by Streamlit, then ask questions about company policies, leave rules, security requirements, work-from-home rules, or cloud architecture guidance.

## How It Works

1. The user submits a question in the Streamlit chat interface.
2. `rag/retriever.py` searches the Chroma database for the most relevant chunks.
3. `llm/loccal_llm.py` sends the question and retrieved context to Ollama.
4. The assistant returns an answer based only on the supplied context.

If the answer is not present in the documents, the model is instructed to respond with: `I could not find that information.`

## Data Sources

The current knowledge base includes:

- Employee Handbook
- Information Security Policy
- Leave Policy
- Work From Home Policy
- Cloud Architecture Guidelines

## Notes

- The repository currently contains a simple `main.py` placeholder, while the actual application lives in `ui/app.py`.
- The local LLM wrapper file is named `llm/loccal_llm.py` in the repository.
- The `chroma_db/` folder is generated from the source documents and can be rebuilt at any time by rerunning ingestion.

## Troubleshooting

- If the app cannot connect to Ollama, make sure the Ollama service is running locally.
- If retrieval seems outdated, rerun the ingestion step after editing any file in `docs/`.
- If Python cannot find the project modules, run the Streamlit command from the repository root.
