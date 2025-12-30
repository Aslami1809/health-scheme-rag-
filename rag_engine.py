# rag_engine.py
import os
import sys
from groq import Groq
from dotenv import load_dotenv

# --- CRITICAL: Load .env from the script's directory ---
# Get the directory where THIS file (rag_engine.py) is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(SCRIPT_DIR, ".env")

# Load .env from the project root (where rag_engine.py lives)
load_dotenv(ENV_PATH)

# Debug: Print where we're looking and what we got
print(f"[DEBUG] Looking for .env at: {ENV_PATH}")
print(f"[DEBUG] GROQ_API_KEY found: {'YES' if os.getenv('GROQ_API_KEY') else 'NO'}")

# Get the API key
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError(
        "❌ GROQ_API_KEY is missing! Make sure `.env` file exists in your project folder (C:\\health-scheme-rag) "
        "and contains: GROQ_API_KEY=your_key_here"
    )

# Initialize Groq client
client = Groq(api_key=api_key)

# --- Rest of your code ---
def load_knowledge_base():
    kb_path = os.path.join(SCRIPT_DIR, "knowledge_base", "schemes.txt")
    print(f"[DEBUG] Loading knowledge base from: {kb_path}")
    with open(kb_path, "r", encoding="utf-8") as f:
        return f.read()

KNOWLEDGE = load_knowledge_base()

def query_rag(user_query: str) -> str:
    prompt = f"""
You are a helpful Indian government health assistant.
Use ONLY this data:

{KNOWLEDGE}

User: {user_query}

Reply in 3-4 lines. Mention scheme name, coverage, and how to apply.
If no match, say: "Visit your nearest e-Seva center."
"""
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.1-8b-instant",  # ✅ Correct model name
        temperature=0.3,
        max_tokens=300,
    )
    return chat_completion.choices[0].message.content.strip()