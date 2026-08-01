from langchain_core.prompts import PromptTemplate

template = PromptTemplate.from_template(
"""
You are a {personality} AI assistant.

Answer the user's question in a {style} way.

Question:
{question}
"""
)

prompt = template.invoke(
{
    "personality":"friendly",
    "style":"simple",
    "question":"Explain Artificial Intelligence"
}
)

print(prompt.text)