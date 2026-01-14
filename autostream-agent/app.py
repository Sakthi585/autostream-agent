import os
from getpass import getpass
from langchain_groq import ChatGroq

from agent.state import AgentState
from agent.intent import detect_intent
from agent.rag import setup_rag
from agent.tools import mock_lead_capture

if not os.getenv("GROQ_API_KEY"):
    os.environ["GROQ_API_KEY"] = getpass("Enter your Groq API Key: ")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

retriever = setup_rag()

state: AgentState = {
    "messages": [],
    "intent": None,
    "name": None,
    "email": None,
    "platform": None
}

def agent_reply(user_input: str, state: AgentState):

    if state["intent"] == "high_intent":
        if state["name"] is None:
            state["name"] = user_input
            return "Thanks 👍 Please share your email address."

        if state["email"] is None:
            state["email"] = user_input
            return "Great! Which creator platform do you use?"

        if state["platform"] is None:
            state["platform"] = user_input
            mock_lead_capture(state["name"], state["email"], state["platform"])
            return "🎉 You’re all set! Our team will contact you shortly."

    intent = detect_intent(user_input, llm)
    state["intent"] = intent

    if intent == "greeting":
        return "Hi  I’m AutoStream Assistant. How can I help you today?"

    if intent == "inquiry":
        docs = retriever.invoke(user_input)
        return docs[0].page_content

    if intent == "high_intent":
        return "Awesome!  What’s your name?"

while True:
    user_input = input("\nUser: ")
    reply = agent_reply(user_input, state)
    print("Agent:", reply)

    if reply.startswith("🎉"):
        break
