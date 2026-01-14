AutoStream – Social to Lead Conversational Agent

This project is a conversational AI agent built for AutoStream, a fictional SaaS product that offers automated video editing tools for content creators. The main goal of this agent is to turn normal user conversations into qualified business leads, instead of just answering questions like a basic chatbot.

The agent can understand what the user wants, answer product and pricing questions correctly, and identify users who are genuinely interested in signing up. Once a user shows high interest, the agent safely collects their details and triggers a mock lead capture process.

Features

Understands different user intents such as greetings, product questions, and sign-up interest

Uses a local knowledge base with RAG to answer pricing and policy questions

Remembers conversation context across multiple messages

Detects high-intent users and starts a lead collection flow

Collects name, email, and creator platform before capturing the lead

Calls a mock backend function only after all details are collected

How to Run the Project

Clone the repository:

git clone <your-github-repo-link>
cd autostream-agent


Install dependencies:

pip install -r requirements.txt


Set your Groq API key:

export GROQ_API_KEY=your_api_key_here


Run the application:

python app.py


Start chatting with the agent in the terminal.

Architecture Explanation

This project follows a modular and easy-to-understand design. The main conversational logic runs in app.py, while supporting components are separated into smaller files for clarity and maintainability.

The language model is accessed through the Groq API using a LLaMA 3.1 model, which provides fast and reliable responses. Intent detection is handled using a mix of simple rule-based checks and LLM reasoning to ensure important actions like sign-ups are never missed.

For answering pricing and policy questions, a Retrieval-Augmented Generation (RAG) approach is used. AutoStream’s product information is stored locally in a JSON file, converted into embeddings using HuggingFace sentence transformers, and searched using a FAISS vector database.

Conversation state is maintained in memory so the agent can remember user details like name, email, and platform across multiple turns. Once the user shows high intent, the agent switches into a lead capture mode and avoids re-classifying intent to prevent errors.

WhatsApp Integration Using Webhooks

To deploy this agent on WhatsApp, a webhook-based setup can be used with the WhatsApp Business API or platforms like Twilio. Incoming WhatsApp messages would be sent to a backend server through webhooks. The backend forwards the message to this agent, gets the response, and sends it back to the user via WhatsApp.

User conversation state can be stored in a database such as Redis or MongoDB, using the WhatsApp number as the identifier. This allows the agent to handle multi-turn conversations reliably and scale to many users.