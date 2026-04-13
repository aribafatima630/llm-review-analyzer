from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import time

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-oss-120b",
    temperature=0.3
)

def summarize_review(review):
    try:
        prompt = f"""
You are an AI assistant that analyzes product reviews.

Task:
1. Give a short 1-line summary
2. Mention sentiment (Positive / Negative / Neutral)

Review:
{review}

Output format:
Summary: ...
Sentiment: ...
"""

        response = llm.invoke(prompt)

        time.sleep(1)

        return response.content.strip()

    except Exception as e:
        return f"Error: {str(e)}"