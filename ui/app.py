import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import streamlit as st

from rag.retriever import search_documents
from llm.loccal_llm import generate_answer

st.set_page_config(
    page_title="Enterprise Knowledge Assistant",
    layout="wide"
)

st.title("Enterprise Knowledge Assistant")

question = st.chat_input(
    "Ask about company policies..."
)

if question:

    with st.chat_message("user"):
        st.write(question)

    docs = search_documents(question)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    answer = generate_answer(
        question=question,
        context=context
    )

    with st.chat_message("assistant"):
        st.write(answer)

        st.divider()

        st.subheader("Sources")

        for doc in docs:
            st.write(
                doc.metadata.get("source")
            )