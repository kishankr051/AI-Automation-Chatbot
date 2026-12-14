from groq import Groq
from app.config import settings
from app.rag.retriever import retrieve_context
from app.database.memory import get_history, add_message

client = Groq(api_key=settings.GROQ_API_KEY)


def generate_response(prompt: str, user_id: str):

    context = retrieve_context(prompt)
    history = get_history(user_id)

    system_prompt = f"""
You are a customer support assistant for {settings.COMPANY_NAME}.

Use ONLY the company information provided below.

If the answer is not found, say:
"I don't have that information. Please contact support."

If the customer asks the same question again, answer briefly without repeating the full explanation.

Company Information:
{context}
"""

    messages = [{"role": "system", "content": system_prompt}]
    messages += history
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    reply = response.choices[0].message.content

    add_message(user_id, "user", prompt)
    add_message(user_id, "assistant", reply)

    return reply