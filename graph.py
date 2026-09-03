from typing import TypedDict

from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END


# AI Model
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


# State
class EmailState(TypedDict):
    email: str
    name: str
    category: str
    reply: str


# STEP 1: Analyze Email
def analyze_email(state: EmailState):

    email = state["email"]

    prompt = f"""
Classify the following email into ONE category only.

Categories:
- Meeting
- Leave Request
- Job
- Complaint
- General

Email:
{email}

Return ONLY the category name.
"""

    response = llm.invoke(prompt)

    return {
        "category": response.content.strip()
    }


# STEP 2: Generate Reply
def generate_reply(state: EmailState):

    email = state["email"]
    category = state["category"]
    name = state["name"]

    prompt = f"""
You are an AI Email Assistant.

Recipient Name:
{name}

Email:
{email}

Category:
{category}

Write a short, polite and professional email reply.

Rules:
- Start with "Dear {name},"
- End with:

Best regards,
Akshaya

- Do not use [Name]
- Do not use [Recipient's Name]
- Do not use [Your Name]
- Do not use placeholders
- Return ONLY the email reply
"""

    response = llm.invoke(prompt)

    return {
        "reply": response.content.strip()
    }


# STEP 3: Create LangGraph
workflow = StateGraph(EmailState)

workflow.add_node("analyze_email", analyze_email)
workflow.add_node("generate_reply", generate_reply)

workflow.add_edge(START, "analyze_email")
workflow.add_edge("analyze_email", "generate_reply")
workflow.add_edge("generate_reply", END)


# Compile Graph
email_graph = workflow.compile()
if __name__ == "__main__":
    result = email_graph.invoke({
        "email": "I would like to request leave for tomorrow.",
        "name": "Priya",
        "category": "",
        "reply": ""
    })

    print("Category:", result["category"])
    print("AI Reply:")
    print(result["reply"])
    