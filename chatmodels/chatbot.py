from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

# Load environment variables
load_dotenv()

# Create Chat Model
model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.7
)

print("=" * 50)
print("🤖 CineSage Chatbot")
print("Type 'exit' to quit")
print("=" * 50)

while True:

    user_input = input("\nYou : ")

    if user_input.lower() == "exit":
        print("\nBot : Goodbye 👋")
        break

    try:

        response = model.invoke(user_input)

        print("\nBot :", response.content)

    except Exception as e:

        print("\nError :", e)