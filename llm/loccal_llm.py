import ollama

MODEL_NAME = "qwen3:4b"

def generate_answer(question: str, context: str):

    prompt = f"""
You are an enterprise policy assistant.

Answer ONLY using the supplied context.

If the answer is not present in the context say:

"I could not find that information."

Context:
{context}

Question:
{question}
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]