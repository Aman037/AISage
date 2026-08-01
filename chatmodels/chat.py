from dotenv import load_dotenv

load_dotenv()

# from langchain.chat_models import init_chat_model

# model = init_chat_model(
#     "openai/gpt-oss-120b",
#     model_provider="groq"
# )
from langchain_mistralai import ChatMistralAI
model = ChatMistralAI(model = "mistral-small-2603",temperature=0.9, max_tokens=60)

response = model.invoke("Poem on Death")

print(response.content)
