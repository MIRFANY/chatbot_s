from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage
from langchain_groq import ChatGroq
import json
from langchain_core.messages import SystemMessage


with open("student_state.json", "r") as f:
    student_state = json.load(f)

def save_state():
    with open("student_state.json", "w") as f:
        json.dump(student_state, f, indent=2)

weak_topics = list(student_state["weak_topics"].keys())

system_prompt = f"""
You are an AI study companion for a college student preparing for an Operating Systems exam.

The student is weak in the following topics: {weak_topics}

Your goal is to help the student score better in exams.
Focus more on weak topics, common mistakes, and exam-oriented explanations.
After explaining a weak topic, ask 1 short check question.
Keep answers concise and relevant for exams.
"""            

load_dotenv()


llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

# Simple in-memory chat history
chat_history = []

print("Type 'exit' to quit")



chat_history = [SystemMessage(content=system_prompt)]

user_input_lower = user_input.lower()

if "deadlock" in user_input_lower:
    student_state["weak_topics"]["Deadlocks"]["confidence"] = "improving"
    save_state()

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    chat_history.append(HumanMessage(content=user_input))

    response = llm.invoke(chat_history)

    chat_history.append(AIMessage(content=response.content))

    print("BOT:", response.content)
