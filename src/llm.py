import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_small_llm():
    # Small model used for lightweight tasks like classification
    return ChatGroq(
        model=os.getenv("SMALL_MODEL"),
        temperature=0,
        api_key=os.getenv("API_KEY"),
    )


def get_main_llm():
    # Main model used for more complex generation tasks
    return ChatGroq(
        model=os.getenv("MAIN_MODEL"),
        temperature=0,
        api_key=os.getenv("API_KEY"),
    )