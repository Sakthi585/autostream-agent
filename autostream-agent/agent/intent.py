from langchain.prompts import PromptTemplate

intent_prompt = PromptTemplate(
    input_variables=["message"],
    template="""
Classify the user's intent into:
- greeting
- inquiry
- high_intent

User message:
{message}

Return ONLY the category name.
"""
)

def detect_intent(message: str, llm):
    msg = message.lower()

    high_intent_keywords = [
        "try", "pro plan", "sign up", "signup",
        "buy", "purchase", "subscribe", "get started"
    ]

    if any(k in msg for k in high_intent_keywords):
        return "high_intent"

    response = llm.invoke(intent_prompt.format(message=message))
    return response.content.strip().lower()
