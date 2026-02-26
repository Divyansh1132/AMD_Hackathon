import os
from create_db import create_db

DB_PATH = os.path.join(os.path.dirname(__file__), "campus.db")

# try to import LangChain components; if not available we'll fallback to simple echo

try:
    from langchain_groq import Groq
    from langchain.sql_database import SQLDatabase
    from langchain.chains import SQLDatabaseChain
    _has_langchain = True
except ImportError:
    _has_langchain = False

_agent = None

def _init_agent():
    global _agent
    if _agent is not None:
        return _agent
    if not _has_langchain:
        return None
    # ensure db exists
    create_db()
    uri = f"sqlite:///{DB_PATH}"
    db = SQLDatabase.from_uri(uri)
    # instantiate groq LLM; assumes GROQ_API_KEY env var set
    llm = Groq(model="llama-3.3-70b")
    chain = SQLDatabaseChain.from_llm(llm=llm, database=db, verbose=False)
    _agent = chain
    return _agent


def ask(query: str) -> str:
    """Ask the Campus Advisor chatbot a question. Returns a text response."""
    if _has_langchain:
        agent = _init_agent()
        if agent is not None:
            try:
                return agent.run(query)
            except Exception as e:
                return f"[agent error] {e}"
    # fallback behaviour
    return f"(chatbot stub) I heard: {query}"
