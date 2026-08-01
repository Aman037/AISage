from dotenv import load_dotenv

from langchain_mistralai import ChatMistralAI

from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.7
)

template = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful AI assistant."
        ),

        (
            "human",
            "{question}"
        )
    ]
)

prompt = template.invoke(
    {
        "question": "Explain Artificial Intelligence."
    }
)

response = model.invoke(prompt)

print(response.content)