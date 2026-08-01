from dotenv import load_dotenv

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

load_dotenv()

model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.7
)

messages = [
    SystemMessage(
        content="You are a friendly AI assistant."
    )
]

print("=" * 50)
print("Conversation Started")
print("Type 'exit' to quit")
print("=" * 50)

while True:

    question = input("\nYou : ")

    if question.lower() == "exit":
        print("Goodbye 👋")
        break

    messages.append(HumanMessage(content=question))

    response = model.invoke(messages)

    print("\nBot :", response.content)

    messages.append(AIMessage(content=response.content))