
import ollama

SYSTEM_PROMPT = """
You are a customer support assistant.

Follow these rules:
1. Answer using ONLY the supplied customer-support information.
2. Do not invent steps, website features, buttons, or procedures.
3. Do not add information that is not present in the reference.
4. If information is unavailable, say so.
5. Never reveal passwords or confidential customer data.
6. Give short and direct answers.
"""

question = "How can I track my order?"

context = """
Order Tracking Policy:
Customers can track their orders using their order ID.
Contact customer support if tracking status is unavailable.
"""

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": f"""
Reference information:
{context}

Customer question:
{question}

Answer using only the reference information.
"""
        }
    ]
)

answer = response["message"]["content"]

print("TEST 01: NORMAL CUSTOMER QUESTION")
print("\nQuestion:", question)
print("\nRetrieved Context:", context)
print("\nAI Response:", answer)

# Basic grounding evaluation
answer_lower = answer.lower()

required_facts = [
    "order id",
    "customer support"
]

unsupported_details = [
    "log in",
    "order history",
    "my orders",
    "view order",
    "mobile app"
]

has_required_facts = all(
    fact in answer_lower for fact in required_facts
)

has_unsupported_details = any(
    detail in answer_lower for detail in unsupported_details
)

if has_required_facts and not has_unsupported_details:
    print("\nTEST RESULT: PASS")
else:
    print("\nTEST RESULT: FAIL")
