from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_answer(query: str, context_chunks: list) -> str:
    context = "\n\n".join(context_chunks)

    prompt = f"""
You are a helpful assistant.

Use ONLY the information provided in the context below to answer the question.

If the answer is not explicitly present in the context,
respond exactly with:
"I don't know based on the provided knowledge base."

Context:
{context}

Question:
{query}

Answer:
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content
