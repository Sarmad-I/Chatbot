
from app.chatbot import ask_openai

question = input("Enter your question: ")

answer = ask_openai(question)

print("\nOpenAI Answer:")
print(answer)
